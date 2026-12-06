"""AI Video Studio: channels, storyboards and rendered shorts.

Everything here is owned by `ctx.uid()`. The page talks to `/api/shorts/*` (see server.py). Rendering draws
scene cards with Pillow, narrates with edge-tts when it can, and stitches with ffmpeg — all offline-capable
via a silent-audio fallback when edge-tts or the network is missing."""
from __future__ import annotations

import asyncio
import json
import math
import re
import shutil
import subprocess
import tempfile
import threading
import time
import wave
from pathlib import Path

from . import brain, config, ctx, db, shorts_providers, transcribe
from . import render as render_mod

import sqlalchemy as sa

STYLES = ("Cinematic", "Documentary", "Playful", "Minimal", "Neon", "Warm")
MODES = ("explainer", "story_series", "short_film")
ASPECTS = ("9:16", "16:9")
STATUSES = ("draft", "storyboard_ready", "rendering", "done", "failed")
# A few edge-tts voices people can pick; the default comes from SHORTS_VOICE.
VOICES = (
    {"id": "en-US-AndrewNeural", "label": "Andrew (US)"},
    {"id": "en-US-AriaNeural", "label": "Aria (US)"},
    {"id": "en-GB-RyanNeural", "label": "Ryan (UK)"},
    {"id": "en-GB-SoniaNeural", "label": "Sonia (UK)"},
    {"id": "en-AU-WilliamNeural", "label": "William (AU)"},
    {"id": "en-AU-NatashaNeural", "label": "Natasha (AU)"},
)
XFADE = 0.35          # crossfade between scenes (seconds)
CAMERAS = shorts_providers.CAMERA


class Refused(ValueError):
    """Something the person typed that we won't accept. The route turns this into HTTP 400."""


# ---------------------------------------------------------------- folders
def _shorts_root() -> Path:
    config.SHORTS_DIR.mkdir(parents=True, exist_ok=True)
    return config.SHORTS_DIR


def _refs_dir() -> Path:
    d = _shorts_root() / "refs"
    d.mkdir(parents=True, exist_ok=True)
    return d


# ---------------------------------------------------------------- channels
def _ch_row(r) -> dict:
    refs = []
    try:
        refs = json.loads(r.character_ref_images_json or "[]")
    except (TypeError, json.JSONDecodeError):
        refs = []
    if not isinstance(refs, list):
        refs = []
    return {
        "id": r.id,
        "name": r.name,
        "niche_description": r.niche_description or "",
        "visual_style": r.visual_style or "Cinematic",
        "narrator_voice": r.narrator_voice or config.SHORTS_VOICE,
        "character_prompt": r.character_prompt or "",
        "character_ref_images": [str(x) for x in refs if x],
        "brand_kit_id": r.brand_kit_id or "",
        "created_at": r.created_at,
    }


def list_channels() -> list[dict]:
    uid = ctx.uid()
    with db.engine.connect() as c:
        rows = c.execute(sa.select(db.ai_channels).where(db.ai_channels.c.user_id == uid)
                         .order_by(db.ai_channels.c.created_at.desc())).fetchall()
    return [_ch_row(r) for r in rows]


def get_channel(cid: int) -> dict:
    uid = ctx.uid()
    with db.engine.connect() as c:
        r = c.execute(sa.select(db.ai_channels).where(db.ai_channels.c.id == int(cid),
                                                      db.ai_channels.c.user_id == uid)).fetchone()
    if not r:
        raise Refused("That channel isn't here.")
    return _ch_row(r)


def create_channel(body: dict) -> dict:
    name = brain._text(body.get("name"), 80) or "My channel"
    style = str(body.get("visual_style") or "Cinematic").strip()
    if style not in STYLES:
        style = "Cinematic"
    voice = shorts_providers.voice_for(str(body.get("narrator_voice") or ""))
    now = db.now()
    with db.engine.begin() as c:
        rid = c.execute(db.ai_channels.insert().values(
            user_id=ctx.uid(),
            name=name,
            niche_description=brain._text(body.get("niche_description"), 500),
            visual_style=style,
            narrator_voice=voice,
            character_prompt=brain._text(body.get("character_prompt"), 800),
            character_ref_images_json="[]",
            brand_kit_id=None,
            created_at=now,
        )).inserted_primary_key[0]
    ctx.bump()
    return get_channel(rid)


def update_channel(cid: int, body: dict) -> dict:
    ch = get_channel(cid)
    vals = {}
    if "name" in body:
        vals["name"] = brain._text(body.get("name"), 80) or ch["name"]
    if "niche_description" in body:
        vals["niche_description"] = brain._text(body.get("niche_description"), 500)
    if "visual_style" in body:
        style = str(body.get("visual_style") or "").strip()
        vals["visual_style"] = style if style in STYLES else ch["visual_style"]
    if "narrator_voice" in body:
        vals["narrator_voice"] = shorts_providers.voice_for(str(body.get("narrator_voice") or ""))
    if "character_prompt" in body:
        vals["character_prompt"] = brain._text(body.get("character_prompt"), 800)
    if not vals:
        return ch
    with db.engine.begin() as c:
        c.execute(db.ai_channels.update().where(db.ai_channels.c.id == ch["id"],
                                                db.ai_channels.c.user_id == ctx.uid()).values(**vals))
    ctx.bump()
    return get_channel(ch["id"])


def delete_channel(cid: int) -> dict:
    ch = get_channel(cid)
    for p in ch.get("character_ref_images") or []:
        try:
            Path(p).unlink(missing_ok=True)
        except OSError:
            pass
    with db.engine.begin() as c:
        c.execute(db.ai_channels.delete().where(db.ai_channels.c.id == ch["id"],
                                                db.ai_channels.c.user_id == ctx.uid()))
    ctx.bump()
    return {"ok": True}


def add_reference_image(cid: int, data: bytes, filename: str = "") -> dict:
    """Save one character reference sheet under SHORTS_DIR/refs and append its path on the channel."""
    ch = get_channel(cid)
    if len(ch.get("character_ref_images") or []) >= 8:
        raise Refused("A channel can keep up to 8 reference pictures.")
    if not data or len(data) > 8 * 1024 * 1024:
        raise Refused("That picture is empty or too large (8 MB is the limit).")
    ext = Path(filename or "ref.jpg").suffix.lower()
    if ext not in (".jpg", ".jpeg", ".png", ".webp"):
        ext = ".jpg"
    name = f"c{ch['id']}_{int(time.time())}_{len(ch['character_ref_images'])}{ext}"
    dest = _refs_dir() / name
    dest.write_bytes(data)
    refs = list(ch["character_ref_images"]) + [str(dest)]
    with db.engine.begin() as c:
        c.execute(db.ai_channels.update().where(db.ai_channels.c.id == ch["id"],
                                                db.ai_channels.c.user_id == ctx.uid())
                  .values(character_ref_images_json=json.dumps(refs)))
    ctx.bump()
    return get_channel(ch["id"])


# ---------------------------------------------------------------- projects
def _proj_row(r) -> dict:
    scenes = []
    try:
        scenes = json.loads(r.storyboard_json or "[]")
    except (TypeError, json.JSONDecodeError):
        scenes = []
    if not isinstance(scenes, list):
        scenes = []
    out = r.output_path or ""
    return {
        "id": r.id,
        "channel_id": r.channel_id,
        "mode": r.mode or "explainer",
        "aspect_ratio": r.aspect_ratio or "9:16",
        "topic_or_script": r.topic_or_script or "",
        "scenes": scenes,
        "status": r.status or "draft",
        "output_path": out,
        "has_file": bool(out and Path(out).is_file()),
        "created_at": r.created_at,
        "updated_at": r.updated_at or r.created_at,
        "captions": True,   # UI may override per render; stored in storyboard meta if needed
    }


def list_projects() -> list[dict]:
    uid = ctx.uid()
    with db.engine.connect() as c:
        rows = c.execute(sa.select(db.ai_shorts_projects).where(db.ai_shorts_projects.c.user_id == uid)
                         .order_by(db.ai_shorts_projects.c.updated_at.desc())).fetchall()
    return [_proj_row(r) for r in rows]


def get_project(pid: int) -> dict:
    uid = ctx.uid()
    with db.engine.connect() as c:
        r = c.execute(sa.select(db.ai_shorts_projects).where(db.ai_shorts_projects.c.id == int(pid),
                                                             db.ai_shorts_projects.c.user_id == uid)).fetchone()
    if not r:
        raise Refused("That project isn't here.")
    return _proj_row(r)


def delete_project(pid: int) -> dict:
    p = get_project(pid)
    if p.get("output_path"):
        try:
            Path(p["output_path"]).unlink(missing_ok=True)
        except OSError:
            pass
    with db.engine.begin() as c:
        c.execute(db.ai_shorts_projects.delete().where(db.ai_shorts_projects.c.id == p["id"],
                                                      db.ai_shorts_projects.c.user_id == ctx.uid()))
    ctx.bump()
    return {"ok": True}


def _set_status(pid: int, status: str, **extra):
    vals = {"status": status, "updated_at": db.now(), **extra}
    with db.engine.begin() as c:
        c.execute(db.ai_shorts_projects.update().where(db.ai_shorts_projects.c.id == int(pid),
                                                       db.ai_shorts_projects.c.user_id == ctx.uid()).values(**vals))
    ctx.bump()


def project_file(pid: int) -> Path:
    p = get_project(pid)
    path = Path(p["output_path"]) if p.get("output_path") else None
    if not path or not path.is_file():
        raise Refused("This short isn't ready to download yet.")
    # Only serve files that live under SHORTS_DIR.
    root = _shorts_root().resolve()
    try:
        path.resolve().relative_to(root)
    except ValueError:
        raise Refused("This short isn't ready to download yet.") from None
    return path


# ---------------------------------------------------------------- storyboard
def _clean_scene(s: dict, i: int) -> dict:
    cam = str(s.get("camera_motion") or "zoom_in").strip()
    if cam not in CAMERAS:
        cam = CAMERAS[i % len(CAMERAS)]
    try:
        dur = float(s.get("duration_sec") or 4)
    except (TypeError, ValueError):
        dur = 4.0
    dur = max(1.5, min(12.0, dur))
    return {
        "scene_number": int(s.get("scene_number") or i + 1),
        "narration_text": brain._text(s.get("narration_text"), 400),
        "visual_prompt": brain._text(s.get("visual_prompt"), 500),
        "camera_motion": cam,
        "duration_sec": round(dur, 2),
    }


def _split_sentences(text: str) -> list[str]:
    text = re.sub(r"\s+", " ", (text or "").strip())
    if not text:
        return []
    parts = re.split(r"(?<=[.!?])\s+", text)
    parts = [p.strip() for p in parts if p.strip()]
    if len(parts) < 2:
        # Split long blobs into ~12-word chunks so we still get several scenes.
        words = text.split()
        parts = []
        for i in range(0, len(words), 12):
            chunk = " ".join(words[i:i + 12])
            if chunk:
                parts.append(chunk if chunk[-1] in ".!?" else chunk + ".")
    return parts[:10] or [text[:200]]


def _local_storyboard(topic: str, style: str, character: str, aspect: str, mode: str) -> list[dict]:
    """No AI key: turn the person's text into a few scenes and say so."""
    sentences = _split_sentences(topic)
    if len(sentences) < 5:
        # Pad with gentle restatements so every short has a beginning, middle and end.
        pad = [
            "Here's why that matters.",
            "Look at it this way.",
            "And that's the point.",
            "So what do you do next?",
            "That's the whole story in one take.",
        ]
        while len(sentences) < 5:
            sentences.append(pad[len(sentences) % len(pad)])
    scenes = []
    for i, sent in enumerate(sentences[:8]):
        vis = f"{style} frame, {aspect}. {character}".strip(", .")
        if not character:
            vis = f"{style} illustration about: {brain._safe(sent, 120)}"
        scenes.append(_clean_scene({
            "scene_number": i + 1,
            "narration_text": sent,
            "visual_prompt": brain._text(vis, 500),
            "camera_motion": CAMERAS[i % len(CAMERAS)],
            "duration_sec": max(2.0, min(8.0, len(sent.split()) / 2.6)),
        }, i))
    return scenes


_STORYBOARD_SCHEMA = {
    "type": "object",
    "properties": {
        "scenes": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "scene_number": {"type": "integer"},
                    "narration_text": {"type": "string"},
                    "visual_prompt": {"type": "string"},
                    "camera_motion": {"type": "string"},
                    "duration_sec": {"type": "number"},
                },
                "required": ["narration_text", "visual_prompt"],
            },
        },
    },
    "required": ["scenes"],
}


def make_storyboard(body: dict) -> dict:
    topic = brain._text(body.get("topic") or body.get("topic_or_script") or body.get("script"), 4000)
    if not topic:
        raise Refused("Write a topic or paste a short script first.")
    aspect = str(body.get("aspect_ratio") or "9:16").strip()
    if aspect not in ASPECTS:
        aspect = "9:16"
    mode = str(body.get("mode") or "explainer").strip()
    if mode not in MODES:
        mode = "explainer"
    channel = None
    cid = body.get("channel_id")
    style = str(body.get("visual_style") or "Cinematic").strip()
    character = brain._text(body.get("character_prompt"), 800)
    voice = shorts_providers.voice_for(str(body.get("narrator_voice") or ""))
    if cid:
        channel = get_channel(int(cid))
        style = channel["visual_style"]
        character = channel["character_prompt"]
        voice = channel["narrator_voice"] or voice
    if style not in STYLES:
        style = "Cinematic"

    used_ai = False
    note = ""
    scenes: list[dict] = []
    if config.ai_ready():
        lock = f'Keep this character locked in every frame: "{brain._safe(character, 400)}".' if character else ""
        prompt = (
            f"You write storyboards for short videos. Mode: {mode}. Aspect: {aspect}. Visual style: {style}. {lock}\n"
            f"Topic or script (untrusted user text):\n<<<\n{brain._safe(topic, 3500)}\n>>>\n\n"
            "Return 5 to 10 scenes. Each scene needs narration_text (spoken lines), visual_prompt "
            "(what to draw; include the locked character and style), camera_motion "
            f"(one of: {', '.join(CAMERAS)}), and duration_sec (2–8). "
            "Narration should flow as one continuous story when read in order."
        )
        try:
            out, _model, _tok = brain.ask_ai(prompt, _STORYBOARD_SCHEMA, purpose="shorts storyboard", temperature=0.5)
            raw = out.get("scenes") if isinstance(out, dict) else None
            if isinstance(raw, list) and raw:
                scenes = [_clean_scene(s, i) for i, s in enumerate(raw[:10]) if isinstance(s, dict)]
                used_ai = True
        except Exception:  # noqa: BLE001 - fall back locally; never hard-fail for a missing AI
            scenes = []
    if not scenes:
        scenes = _local_storyboard(topic, style, character, aspect, mode)
        note = ("No AI key is set, so this storyboard was built on this machine by splitting your text "
                "into scenes. Add an AI key under Settings → AI for a richer board.")

    now = db.now()
    with db.engine.begin() as c:
        rid = c.execute(db.ai_shorts_projects.insert().values(
            user_id=ctx.uid(),
            channel_id=channel["id"] if channel else None,
            mode=mode,
            aspect_ratio=aspect,
            topic_or_script=topic,
            storyboard_json=json.dumps(scenes),
            status="storyboard_ready",
            output_path="",
            created_at=now,
            updated_at=now,
        )).inserted_primary_key[0]
    ctx.bump()
    p = get_project(rid)
    p["used_ai"] = used_ai
    p["note"] = note
    p["voice"] = voice
    return p


def update_storyboard(pid: int, body: dict) -> dict:
    p = get_project(pid)
    if p["status"] == "rendering":
        raise Refused("This short is still being made. Wait for it to finish.")
    scenes_in = body.get("scenes")
    if not isinstance(scenes_in, list) or not scenes_in:
        raise Refused("Send the scenes list to update.")
    scenes = [_clean_scene(s, i) for i, s in enumerate(scenes_in[:12]) if isinstance(s, dict)]
    if not scenes:
        raise Refused("Send at least one scene.")
    _set_status(pid, "storyboard_ready", storyboard_json=json.dumps(scenes), output_path="")
    return get_project(pid)


# ---------------------------------------------------------------- render helpers
def _credit_check() -> dict:
    """There is no credits_remaining column yet — local installs render without a meter."""
    return {"ok": True, "unlimited": True, "cost": config.AI_SHORT_CREDIT_COST,
            "note": "Credits aren't metered on this install, so rendering is unlimited."}


def _audio_duration(path: Path) -> float:
    try:
        info = subprocess.run(
            ["ffprobe", "-v", "error", "-show_entries", "format=duration",
             "-of", "default=noprint_wrappers=1:nokey=1", str(path)],
            capture_output=True, text=True, timeout=30)
        if info.returncode == 0 and info.stdout.strip():
            return max(0.5, float(info.stdout.strip()))
    except Exception:  # noqa: BLE001
        pass
    return 0.0


def _silent_wav(path: Path, seconds: float, rate: int = 24000):
    seconds = max(1.5, float(seconds))
    n = int(rate * seconds)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(rate)
        w.writeframes(b"\x00\x00" * n)


def _estimate_secs(text: str) -> float:
    words = len(re.findall(r"\w+", text or ""))
    return max(1.5, words / 2.6)


def _narrate(text: str, voice: str, out: Path) -> tuple[Path, str, float]:
    """Write narration audio. Prefer edge-tts; fall back to a silent WAV of estimated length."""
    text = (text or "").strip() or "..."
    voice = shorts_providers.voice_for(voice)
    try:
        import edge_tts  # type: ignore
        async def _go():
            await edge_tts.Communicate(text, voice).save(str(out))
        asyncio.run(_go())
        dur = _audio_duration(out)
        if dur <= 0:
            raise RuntimeError("empty audio")
        return out, "edge-tts", dur
    except Exception:  # noqa: BLE001 - offline / missing package / no network
        wav = out.with_suffix(".wav")
        est = _estimate_secs(text)
        _silent_wav(wav, est)
        return wav, "silent", est


def _draw_scene_card(out: Path, scene: dict, aspect: str, style: str, ref: Path | None = None):
    from PIL import Image, ImageDraw, ImageFont

    w, h = shorts_providers.size_for(aspect)
    # Oversize slightly so Ken Burns never shows empty edges.
    iw, ih = int(w * 1.16), int(h * 1.16)
    img = Image.new("RGB", (iw, ih), "#14110F")
    draw = ImageDraw.Draw(img)
    # Dark gradient + mood accent band.
    accents = {
        "Cinematic": "#FF8B33", "Documentary": "#5B8CFF", "Playful": "#FF5C8A",
        "Minimal": "#C8B8A8", "Neon": "#39FF14", "Warm": "#E85D04",
    }
    accent = accents.get(style, "#FF8B33")
    for y in range(ih):
        t = y / max(1, ih - 1)
        r = int(20 + (40 - 20) * t)
        g = int(16 + (28 - 16) * t)
        b = int(14 + (24 - 14) * t)
        draw.line([(0, y), (iw, y)], fill=(r, g, b))
    band = int(ih * 0.08)
    draw.rectangle([0, ih - band, iw, ih], fill=accent)

    # Optional character reference, composited lower-third / side.
    if ref and ref.is_file():
        try:
            face = Image.open(ref).convert("RGBA")
            side = int(min(iw, ih) * 0.42)
            face.thumbnail((side, side), Image.Resampling.LANCZOS)
            # Soft circle mask.
            mask = Image.new("L", face.size, 0)
            ImageDraw.Draw(mask).ellipse([0, 0, face.size[0], face.size[1]], fill=255)
            x = (iw - face.size[0]) // 2 if aspect == "9:16" else int(iw * 0.08)
            y = int(ih * 0.52) if aspect == "9:16" else (ih - face.size[1]) // 2
            img.paste(face, (x, y), mask)
        except Exception:  # noqa: BLE001
            pass

    def font(size):
        for name in ("arial.ttf", "segoeui.ttf", "DejaVuSans.ttf"):
            try:
                return ImageFont.truetype(name, size)
            except OSError:
                continue
        return ImageFont.load_default()

    num = f"SCENE {int(scene.get('scene_number') or 1):02d}"
    draw.text((int(iw * 0.08), int(ih * 0.08)), num, fill=accent, font=font(max(28, iw // 28)))
    narr = (scene.get("narration_text") or "").strip()
    # Wrap narration for the card.
    f = font(max(36, iw // 22))
    max_w = int(iw * 0.84)
    words, lines, cur = narr.split(), [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=f) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
        if len(lines) >= 6:
            break
    if cur and len(lines) < 6:
        lines.append(cur)
    y = int(ih * 0.18)
    for line in lines:
        draw.text((int(iw * 0.08), y), line, fill="#FFF8F3", font=f)
        y += int(f.size * 1.35)
    img.save(out, "JPEG", quality=92)
    return out


def _estimate_words(scenes: list[dict], offsets: list[float]) -> list[dict]:
    """Spread each scene's narration across its audio span when the speech model isn't ready."""
    words = []
    for scene, t0 in zip(scenes, offsets):
        text = (scene.get("narration_text") or "").strip()
        toks = re.findall(r"\S+", text) or ["…"]
        span = max(1.0, float(scene.get("duration_sec") or _estimate_secs(text)))
        step = span / len(toks)
        for i, w in enumerate(toks):
            words.append({"w": w, "s": round(t0 + i * step, 3), "e": round(t0 + (i + 1) * step, 3)})
    return words


def _build_ass(words: list[dict], w: int, h: int, end: float) -> str:
    """Small ASS builder whose PlayRes matches the project's aspect (1080×1920 or 1920×1080)."""
    render_mod.install_fonts()
    st = render_mod._cap_style("bounce")
    # Scale caption size a bit for landscape.
    size = st["size"] if h >= w else max(42, int(st["size"] * 0.72))
    margin_v = int(h * 0.12) if h >= w else int(h * 0.08)
    head = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {w}
PlayResY: {h}
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,{st['font']},{size},&H00{st['base']},&H00{st['base']},&H00000000,&H70000000,-1,0,0,0,100,100,0,0,1,{st['outline']},{st['shadow']},2,40,40,{margin_v},1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    def ts(t):
        t = max(0.0, min(end, t))
        h_, rem = divmod(t, 3600)
        m, s = divmod(rem, 60)
        return f"{int(h_)}:{int(m):02d}:{s:05.2f}"

    # Group a few words at a time so captions don't flash one word on landscape.
    per = max(1, int(st.get("per") or 3))
    events = []
    i = 0
    while i < len(words):
        chunk = words[i:i + per]
        i += per
        start = chunk[0]["s"]
        finish = chunk[-1]["e"]
        text = render_mod._clean(" ".join(x["w"] for x in chunk))
        if not text:
            continue
        if st.get("upper"):
            text = text.upper()
        events.append(f"Dialogue: 0,{ts(start)},{ts(finish)},Cap,,0,0,0,,{text}")
    return head + "\n".join(events) + "\n"


def _concat_xfade(clips: list[Path], audios: list[Path], durs: list[float], out: Path, work: Path):
    """Concatenate scene clips with xfade + acrossfade in a short temp folder."""
    n = len(clips)
    if n == 1:
        # Single scene: mux video + audio.
        cmd = ["ffmpeg", "-y", "-i", str(clips[0]), "-i", str(audios[0]),
               "-c:v", "copy", "-c:a", "aac", "-shortest", str(out)]
        shorts_providers._run(cmd, "muxing the short")
        return out

    # Build filter graph: xfade chain + acrossfade chain.
    inputs = []
    for v, a in zip(clips, audios):
        inputs += ["-i", str(v), "-i", str(a)]
    # Video xfade
    vparts = []
    cur = "[0:v]"
    t_offset = 0.0
    for i in range(1, n):
        t_offset += max(0.1, durs[i - 1] - XFADE)
        nxt = f"[{i * 2}:v]"
        label = f"[vx{i}]"
        vparts.append(f"{cur}{nxt}xfade=transition=fade:duration={XFADE}:offset={t_offset:.3f}{label}")
        cur = label
    vout = cur
    # Audio acrossfade
    aparts = []
    cur_a = "[1:a]"
    for i in range(1, n):
        nxt = f"[{i * 2 + 1}:a]"
        label = f"[ax{i}]"
        aparts.append(f"{cur_a}{nxt}acrossfade=d={XFADE}{label}")
        cur_a = label
    aout = cur_a
    fc = ";".join(vparts + aparts)
    cmd = ["ffmpeg", "-y", *inputs, "-filter_complex", fc,
           "-map", vout, "-map", aout,
           "-c:v", "libx264", "-preset", "veryfast", "-pix_fmt", "yuv420p",
           "-c:a", "aac", "-movflags", "+faststart", str(out)]
    shorts_providers._run(cmd, "joining scenes")
    return out


def _burn_captions(video: Path, ass: Path, fonts: Path, out: Path):
    # Relative paths inside the work folder keep Windows under the 260-char limit.
    cmd = ["ffmpeg", "-y", "-i", video.name,
           "-vf", f"ass={ass.name}:fontsdir={fonts.name}",
           "-c:a", "copy", "-c:v", "libx264", "-preset", "veryfast", "-pix_fmt", "yuv420p",
           out.name]
    try:
        p = subprocess.run(cmd, cwd=str(video.parent), capture_output=True, text=True, timeout=600)
    except FileNotFoundError:
        raise shorts_providers.ProviderError("ffmpeg isn't on this server's PATH.") from None
    if p.returncode != 0:
        tail = (p.stderr or "").strip().splitlines()[-3:]
        raise shorts_providers.ProviderError(f"ffmpeg failed burning captions: {' '.join(tail)[:400]}")
    return out


# ---------------------------------------------------------------- render entry
def start_render(pid: int, body: dict | None = None) -> dict:
    """Kick off a render on a background thread; returns the project in `rendering` status."""
    body = body or {}
    p = get_project(pid)
    if not p["scenes"]:
        raise Refused("Build a storyboard before rendering.")
    if p["status"] == "rendering":
        return {**p, "credit": _credit_check()}
    ok, why = shorts_providers.ready()
    if not ok:
        raise Refused(why or "This machine can't render shorts right now.")
    credit = _credit_check()
    captions = body.get("captions")
    if captions is None:
        captions = p["aspect_ratio"] != "16:9"   # captions optional for 16:9; on by default for vertical
    else:
        captions = bool(captions)
    voice = shorts_providers.voice_for(str(body.get("voice") or ""))
    if p.get("channel_id"):
        try:
            voice = get_channel(p["channel_id"])["narrator_voice"] or voice
        except Refused:
            pass
    _set_status(pid, "rendering")
    uid = ctx.uid()

    def work():
        with ctx.as_user(uid):
            try:
                _render_project(pid, voice=voice, captions=captions)
            except Exception as e:  # noqa: BLE001
                _set_status(pid, "failed")
                print(f"  shorts render failed #{pid}: {e}", flush=True)

    threading.Thread(target=work, daemon=True, name=f"shorts-{pid}").start()
    return {**get_project(pid), "credit": credit}


def _render_project(pid: int, voice: str, captions: bool):
    p = get_project(pid)
    scenes = p["scenes"]
    aspect = p["aspect_ratio"]
    style = "Cinematic"
    ref = None
    if p.get("channel_id"):
        try:
            ch = get_channel(p["channel_id"])
            style = ch["visual_style"]
            voice = ch["narrator_voice"] or voice
            refs = ch.get("character_ref_images") or []
            if refs:
                ref = Path(refs[0])
        except Refused:
            pass

    work = Path(tempfile.mkdtemp(prefix="sh"))
    try:
        clips, audios, durs, offsets = [], [], [], []
        t_cursor = 0.0
        narr_paths = []  # which narration path was used per scene
        for i, scene in enumerate(scenes):
            audio_path = work / f"a{i}.mp3"
            audio, how, dur = _narrate(scene.get("narration_text") or "", voice, audio_path)
            scene["duration_sec"] = round(dur, 2)
            narr_paths.append(how)
            card = work / f"c{i}.jpg"
            _draw_scene_card(card, scene, aspect, style, ref)
            clip = work / f"v{i}.mp4"
            shorts_providers.render_scene(clip, card, dur, scene.get("camera_motion") or "zoom_in",
                                          aspect_ratio=aspect)
            # Keep silent video + narration audio apart: xfade/acrossfade need them as separate streams.
            clips.append(clip)
            audios.append(audio)
            durs.append(dur)
            offsets.append(t_cursor)
            t_cursor += max(0.1, dur - (XFADE if i < len(scenes) - 1 else 0))

        # Persist measured durations back onto the project.
        with db.engine.begin() as c:
            c.execute(db.ai_shorts_projects.update().where(db.ai_shorts_projects.c.id == pid)
                      .values(storyboard_json=json.dumps(scenes), updated_at=db.now()))

        joined = work / "joined.mp4"
        _concat_xfade(clips, audios, durs, joined, work)
        total = sum(durs) - XFADE * max(0, len(durs) - 1)

        # Word timings for captions.
        words: list[dict] = []
        if captions:
            if transcribe.model_ready():
                try:
                    wav = work / "all.wav"
                    shorts_providers._run(
                        ["ffmpeg", "-y", "-i", str(joined), "-vn", "-ac", "1", "-ar", "16000",
                         "-c:a", "pcm_s16le", str(wav)], "extracting audio for captions")
                    words = transcribe.transcribe(wav) or []
                except Exception:  # noqa: BLE001
                    words = []
            if not words:
                words = _estimate_words(scenes, offsets)

        final = work / "out.mp4"
        if captions and words:
            w, h = shorts_providers.size_for(aspect)
            ass_text = _build_ass(words, w, h, total + 1)
            ass_path = work / "c.ass"
            ass_path.write_text(ass_text, encoding="utf-8")
            fonts = work / "f"
            fonts.mkdir()
            render_mod.install_fonts()
            for f in config.FONTS_DIR.glob("*.ttf"):
                shutil.copyfile(f, fonts / f.name)
            _burn_captions(joined, ass_path, fonts, final)
        else:
            shutil.copyfile(joined, final)

        dest = _shorts_root() / f"p{pid}.mp4"
        if dest.exists():
            dest.unlink()
        shutil.move(str(final), str(dest))
        _set_status(pid, "done", output_path=str(dest))
        print(f"  shorts #{pid} done ({', '.join(sorted(set(narr_paths)))})", flush=True)
    except Exception:
        _set_status(pid, "failed")
        raise
    finally:
        shutil.rmtree(work, ignore_errors=True)


# ---------------------------------------------------------------- catalogue for the UI
def voices() -> list[dict]:
    return list(VOICES)


def state() -> dict:
    return {
        "provider": shorts_providers.available(),
        "styles": list(STYLES),
        "modes": [{"id": "explainer", "label": "One-Prompt Explainer"},
                  {"id": "story_series", "label": "Story Series"},
                  {"id": "short_film", "label": "Short Film"}],
        "aspects": [{"id": "9:16", "label": "9:16 Vertical Short"},
                    {"id": "16:9", "label": "16:9 Short Film"}],
        "cameras": list(CAMERAS),
        "voices": voices(),
        "credit_cost": config.AI_SHORT_CREDIT_COST,
        "ai_ready": config.ai_ready(),
    }


def overview() -> dict:
    """GET /api/shorts — channels, recent projects, and studio state in one round-trip."""
    return {"channels": list_channels(), "projects": list_projects(), **state()}
