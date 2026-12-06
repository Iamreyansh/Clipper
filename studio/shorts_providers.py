"""Where an AI Video Studio scene's picture comes from.

Two ways to make a scene, chosen by SHORTS_VISUAL_PROVIDER in .env:

    local_free  (the default)  draw the frame here with Pillow and animate it with ffmpeg. Costs nothing,
                               needs no key, and works on a laptop with no internet.
    api                       the same interface with a paid image-to-video service behind it. Not wired to
                               anything yet: `ready()` says so and `render_scene()` explains, so the rest of
                               the studio can be built and tested now and the service dropped in later.

A scene is one still picture plus a camera move over it. The picture is either the channel's own character
reference image or a card drawn from the scene's text: a dark gradient, the narration's opening line as
typography, and a mood accent. Either way ffmpeg turns it into a moving clip of exactly the length the
narration needs."""
import shutil
import subprocess
from pathlib import Path

from . import config

SIZES = {"9:16": (1080, 1920), "16:9": (1920, 1080)}
CAMERA = ("zoom_in", "zoom_out", "pan_left", "pan_right", "drift")     # what a scene may ask the camera to do


class ProviderError(RuntimeError):
    """The chosen provider couldn't make the picture. The message is shown to the person rendering."""


def provider() -> str:
    p = config.SHORTS_VISUAL_PROVIDER
    return p if p in ("local_free", "api") else "local_free"


def ready() -> tuple[bool, str]:
    """(can render here, why not) — the UI shows this before anyone presses Render."""
    if provider() == "api":
        return False, ("No image-to-video service is connected yet. Set SHORTS_VISUAL_PROVIDER=local_free "
                       "in .env to render on this machine for free.")
    if shutil.which("ffmpeg") is None:
        return False, "ffmpeg isn't on this server's PATH, so scenes can't be animated."
    try:
        from PIL import Image, ImageDraw, ImageFont  # noqa: F401
    except Exception:  # noqa: BLE001
        return False, "Pillow isn't installed (it's in requirements.txt), so scenes can't be drawn."
    return True, ""


def size_for(aspect_ratio: str) -> tuple[int, int]:
    return SIZES.get((aspect_ratio or "").strip(), SIZES["9:16"])


def voice_for(voice: str) -> str:
    return (voice or "").strip() or config.SHORTS_VOICE


# ---------------------------------------------------------------- the free one: drawn here, animated by ffmpeg
def render_scene(out: Path, picture: Path, duration: float, camera: str = "zoom_in", fps: int = 0,
                 aspect_ratio: str = "9:16") -> Path:
    """Turn one still `picture` into a `duration`-second clip at `out`, moving the camera over it.

    The still is drawn at 116% of the frame so a pan never runs off its edge, and zoompan is fed a single
    image that it expands into `frames` pictures — the usual way to get a Ken Burns move out of a still.
    Every position is worked out from the output frame number rather than accumulated, so the move is the
    same on a fast machine as on a slow one."""
    fps = fps or config.SHORTS_FPS
    w, h = size_for(aspect_ratio)
    if duration <= 0:
        raise ProviderError("A scene needs a length of at least a fraction of a second.")
    frames = max(2, round(duration * fps))
    move = camera if camera in CAMERA else "zoom_in"
    span = max(1, frames - 1)
    if move == "zoom_out":
        z = f"1.12-0.12*on/{span}"
    elif move in ("pan_left", "pan_right"):
        z = "1.10"
    else:
        z = f"1+0.12*on/{span}"
    if move == "pan_left":
        x = f"(iw-iw/zoom)*on/{span}"
    elif move == "pan_right":
        x = f"(iw-iw/zoom)*(1-on/{span})"
    else:
        x = "(iw-iw/zoom)/2"
    vf = (f"scale={w * 2}:{h * 2}:flags=lanczos,"
          f"zoompan=z='{z}':x='{x}':y='(ih-ih/zoom)/2':d={frames}:s={w}x{h}:fps={fps},"
          f"format=yuv420p")
    cmd = ["ffmpeg", "-y", "-i", str(picture), "-vf", vf, "-frames:v", str(frames),
           "-c:v", "libx264", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-an", str(out)]
    _run(cmd, "animating a scene")
    return out


def _run(cmd: list, what: str):
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=600)
    except FileNotFoundError:
        raise ProviderError("ffmpeg isn't on this server's PATH.") from None
    except subprocess.TimeoutExpired:
        raise ProviderError(f"ffmpeg took too long {what}.") from None
    if p.returncode != 0:
        tail = (p.stderr or "").strip().splitlines()[-3:]
        raise ProviderError(f"ffmpeg failed {what}: {' '.join(tail)[:400]}")


# ---------------------------------------------------------------- the paid one: a stub with a clean edge
def api_render(out: Path, prompt: str, aspect_ratio: str = "9:16", image_urls: list | None = None,
               duration: float = 0, camera: str = "") -> Path:
    """Hand one scene to a hosted image-to-video service. Nothing is wired up yet.

    This is the seam Higgsfield, fal.ai (Veo / Kling / Seedance) and friends plug into: everything the
    caller knows — the scene's text, which way the frame is cut, and the channel's reference pictures —
    arrives here already cleaned up, so an adapter only has to POST it and save what comes back."""
    raise ProviderError(
        "SHORTS_VISUAL_PROVIDER=api, but no image-to-video service is connected yet. "
        "Point this at your fal.ai/Higgsfield account in studio/shorts_providers.py, "
        "or set SHORTS_VISUAL_PROVIDER=local_free to render on this machine for nothing.")


def available() -> dict:
    """What the settings page shows: which providers exist, and which one is on."""
    ok, why = ready()
    return {"current": provider(), "ready": ok, "why": why,
            "options": [{"id": "local_free", "label": "Draw here (free)", "ready": ok},
                        {"id": "api", "label": "Image-to-video service", "ready": False}]}
