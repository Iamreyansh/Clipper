"""AI Video Studio: storyboard → local_free render → a real MP4, for both 9:16 and 16:9.

Runs with no AI key, no network and no speech model. edge-tts may be missing; narration then falls
back to a silent WAV and the short is still written."""
import os
import sys
import tempfile
import time
from pathlib import Path

os.environ["SAWPD_DATA"] = tempfile.mkdtemp(prefix="pc-shorts-")
os.environ.update(DATABASE_URL="", SAWPD_VERIFY_EMAIL="0", SAWPD_AI_KEY="", SAWPD_AI_KEY_FILE="",
                  SAWPD_FETCH_MODEL="0", SHORTS_VISUAL_PROVIDER="local_free")
# Keep ffmpeg findable for the suite when the person set PATH in the environment.
sys.path.insert(0, ".")

from studio import auth, ctx, db, shorts_studio  # noqa: E402

db.init()
fails = []


def check(n, got, want=True):
    ok = want(got) if callable(want) else got == want
    print(("PASS " if ok else "FAIL ") + n + ("" if ok else f"   got {got!r}"))
    if not ok:
        fails.append(n)


u, _ = auth._create("shorts@example.com", "Shorts", password_hash="x")
ctx.set_uid(u.id)

# Overview / state without crashing
st = shorts_studio.state()
check("studio state lists aspects", set(a["id"] for a in st["aspects"]), {"9:16", "16:9"})
check("local_free provider is current", st["provider"]["current"], "local_free")
check("provider ready (ffmpeg + Pillow)", st["provider"]["ready"], True)

ch = shorts_studio.create_channel({"name": "Demo channel", "visual_style": "Cinematic",
                                   "character_prompt": "A friendly orange robot narrator"})
check("channel created", bool(ch.get("id")))
check("channel listed", any(c["id"] == ch["id"] for c in shorts_studio.list_channels()))


def run_aspect(aspect: str):
    topic = ("AI Video Studio turns a topic into scenes. "
             "Each scene has narration and a camera move. "
             "The free renderer draws cards and zooms. "
             "Captions can burn in when wanted. "
             "Both vertical and horizontal frames work offline.")
    board = shorts_studio.make_storyboard({
        "topic": topic, "aspect_ratio": aspect, "mode": "explainer", "channel_id": ch["id"],
    })
    check(f"{aspect} storyboard without AI", board.get("used_ai") is False)
    check(f"{aspect} storyboard has scenes", len(board.get("scenes") or []) >= 5)
    check(f"{aspect} status storyboard_ready", board.get("status"), "storyboard_ready")
    check(f"{aspect} note explains local board", "No AI key" in (board.get("note") or ""))

    # Trim to 3 scenes so the smoke test stays fast (Ken Burns is the slow step).
    scenes = board["scenes"][:3]
    for s in scenes:
        s["duration_sec"] = 1.6
    shorts_studio.update_storyboard(board["id"], {"scenes": scenes})

    # Render synchronously so the test does not race a background thread.
    shorts_studio._set_status(board["id"], "rendering")
    shorts_studio._render_project(board["id"], voice=ch["narrator_voice"], captions=(aspect == "9:16"))
    done = shorts_studio.get_project(board["id"])
    check(f"{aspect} status done", done.get("status"), "done")
    path = Path(done.get("output_path") or "")
    check(f"{aspect} output path under shorts", path.is_file() and path.suffix == ".mp4")
    check(f"{aspect} mp4 has bytes", path.stat().st_size > 2000 if path.is_file() else False)
    # ffprobe confirms it is a real video with a duration
    import subprocess
    probe = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "default=noprint_wrappers=1:nokey=1", str(path)],
        capture_output=True, text=True, timeout=30)
    dur = float(probe.stdout.strip() or 0) if probe.returncode == 0 else 0
    check(f"{aspect} mp4 has duration", dur >= 3.0)
    return done


t0 = time.time()
run_aspect("9:16")
run_aspect("16:9")
check("both aspects finished in under 3 minutes", time.time() - t0 < 180)

# Credits never raise
cred = shorts_studio._credit_check()
check("credits unlimited locally", cred.get("unlimited") is True)

print(f"\n{len(fails)} failed" if fails else "\nAll shorts checks passed.")
sys.exit(1 if fails else 0)
