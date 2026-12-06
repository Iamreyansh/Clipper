"""Speech model list (English only), download integrity hooks, script handling, and the second machine
never using the wrong language's answer. Runs against the code directly, with its own empty data folder;
nothing is downloaded from the internet."""
import hashlib
import io
import os
import shutil
import sys
import tarfile
import tempfile
import time
from pathlib import Path

os.environ["SAWPD_DATA"] = tempfile.mkdtemp(prefix="pc-speech-")
os.environ.pop("SAWPD_MODELS", None)
os.environ.update(DATABASE_URL="", SAWPD_ACCOUNTS="0", SAWPD_FETCH_MODEL="0", SAWPD_AI_KEY="", SAWPD_AI_KEY_FILE="",
                  SAWPD_PUBLIC_URL="http://127.0.0.1:8765")
sys.path.insert(0, ".")
from fastapi.testclient import TestClient  # noqa: E402

from studio import brain, config, creators, db, fetch_model, jobs, live, server, transcribe  # noqa: E402

db.init()
fails = []
BASE = "http://127.0.0.1:8765"
ORIGIN = {"Origin": BASE}
c = TestClient(server.app, base_url=BASE, follow_redirects=False)


def check(name, got, want=True):
    ok = want(got) if callable(want) else got == want
    print(("PASS " if ok else "FAIL ") + name + ("" if ok else f"   got {ascii(got)}"))
    ok or fails.append(name)


assert str(config.MODELS_DIR).startswith(os.environ["SAWPD_DATA"]), "the test must only touch its own folder"
downloads = []


def archive(name):
    src = Path(tempfile.mkdtemp(prefix="pc-tar-")) / name
    src.mkdir()
    for n in ("tokens.txt", "encoder.int8.onnx", "decoder.int8.onnx", "joiner.int8.onnx"):
        (src / n).write_bytes(b"model")
    out = io.BytesIO()
    with tarfile.open(fileobj=out, mode="w:bz2") as t:
        t.add(src, arcname=name)
    return out.getvalue()


ARCHIVES = {k: archive(m[1]) for k, m in fetch_model.MODELS.items()}
tampered = set()


class Answer(io.BytesIO):
    def __init__(self, data):
        super().__init__(data)
        self.headers = {"Content-Length": str(len(data))}


def fake_open(url, timeout=None, context=None):
    downloads.append(url)
    lang = next(k for k, m in fetch_model.MODELS.items() if m[2] == url)
    return Answer(ARCHIVES[lang] + (b"changed" if lang in tampered else b""))


check("only English is a known speech language", sorted(fetch_model.MODELS), ["en"])
check("Arabic is not a downloadable speech model", fetch_model.known("ar"), False)
fetch_model.urllib.request.urlopen = fake_open
check("English starts missing", fetch_model.status("en"), "missing")

# ---- routes: list, unknown language, CSRF
r = c.get("/api/speech").json()["models"]
check("the page lists English with its size", [(m["lang"], m["state"], m["size_mb"] > 0) for m in r],
      [("en", "missing", True)])
check("an unknown language is refused", c.post("/api/speech/xx", headers=ORIGIN).status_code, 400)
check("Arabic download is refused", c.post("/api/speech/ar", headers=ORIGIN).status_code, 400)
check("another website cannot start a download", c.post("/api/speech/en", headers={"Origin": "https://evil.example"}).status_code, 403)
check("...and nothing was downloaded", downloads, [])

# ---- fingerprint check (temporarily give English a known SHA)
real_en = fetch_model.MODELS["en"]
want = hashlib.sha256(ARCHIVES["en"]).hexdigest()
fetch_model.MODELS["en"] = real_en[:5] + (want,)
tampered.add("en")
try:
    fetch_model.ensure("en")
    said = ""
except RuntimeError as e:
    said = str(e)
check("a downloaded file with the wrong fingerprint is refused, in plain words",
      ("not the one it expects" in said and "Nothing was unpacked" in said, fetch_model.ready("en")), (True, False))
check("...the reason is shown on the Speech models page", "not the expected one" in fetch_model.state["en"]["error"], True)
check("...and nothing is left behind", sorted(p.name for p in config.MODELS_DIR.iterdir()) if config.MODELS_DIR.exists() else [], [])
tampered.clear()
downloads.clear()
fetch_model.MODELS["en"] = real_en[:5] + (want,)

check("the owner can start the English download", c.post("/api/speech/en", headers=ORIGIN).status_code, 200)
for _ in range(100):
    if fetch_model.status("en") == "ready":
        break
    time.sleep(0.05)
check("English arrives whole", (fetch_model.ready("en"), sorted(p.name for p in fetch_model.folder("en").iterdir())),
      (True, ["decoder.int8.onnx", "encoder.int8.onnx", "joiner.int8.onnx", "tokens.txt"]))
check("asking again downloads nothing more", (c.post("/api/speech/en", headers=ORIGIN).status_code, len(downloads)), (200, 1))
check("English can't be removed", c.delete("/api/speech/en", headers=ORIGIN).status_code, 400)

# ---- choosing the language
check("Arabic as a spoken language falls back to English", jobs.clean_options({"lang": "ar"}), {"lang": "en"})
check("an unknown language becomes English", jobs.clean_options({"lang": "xx"}), {"lang": "en"})
check("videos are English unless chosen", jobs.DEFAULTS["lang"], "en")
check("a creator cannot be set to Arabic speech", creators._clean({"lang": "ar"}), {"lang": "en"})
check("...but not a made-up language", creators._clean({"lang": "<b>"}), {"lang": "en"})

# ---- Arabic script in transcripts/captions still works (not a speech-model download)
tokens = ["▁ال", "ك", "ت", "ا", "بُ", "▁جـ", "ميل", "،", "▁ok"]
words = transcribe._words(tokens, [0.0, 0.1, 0.2, 0.3, 0.4, 0.6, 0.7, 0.8, 1.0], 0, 32000)
check("Arabic pieces join into words, vowel marks and the stretching line removed, punctuation kept",
      [w["w"] for w in words], ["الكتاب", "جميل،", "ok"])
check("live word matching works in Arabic letters", (live._plain("الكتابُ"), live._plain("Clip-That!")), ("الكتاب", "clipthat"))

from studio import roman  # noqa: E402
check("Arabic without the AI is spelled in Roman letters the caption font can draw, hamza and commas too",
      roman.to_roman("قابلت نوران أنا، إن شاء الله؟"), lambda t: not roman.OTHER_SCRIPT.search(t) and "," in t and "?" in t)

arabic = "[1] " + "مرحبا بكم في الحلقة الجديدة سبسكرايب " * 3
check("an Arabic transcript gets the note", brain.ARABIC_NOTE in brain._rules(15, 60, arabic), True)
check("an English one does not", brain.ARABIC_NOTE in brain._rules(15, 60, "[1] hello and welcome back " * 5), False)

# ---- the second machine: never the wrong language's model
class Reply:
    def __init__(self, code, body):
        self.status_code, self.body = code, body

    def raise_for_status(self):
        if self.status_code >= 400:
            raise RuntimeError(self.status_code)

    def json(self):
        return self.body


import httpx  # noqa: E402
real_post = httpx.post
piece = [transcribe.np.zeros(16000, dtype="float32")]
old = {"pieces": [{"tokens": ["▁hi"], "timestamps": [0.0]}]}
httpx.post = lambda *a, **k: Reply(200, old)               # older machine: answers with no language field
try:
    transcribe._decode_remote(piece, "fr")
    got = "used"
except transcribe.RemoteLacks:
    got = "refused"
check("an older machine's English answer is not used for another language", got, "refused")
check("...but still used for English", transcribe._decode_remote(piece, "en"), [(["▁hi"], [0.0])])
httpx.post = lambda *a, **k: Reply(409, {})
try:
    transcribe._decode_remote(piece, "fr")
    got = "used"
except transcribe.RemoteLacks:
    got = "refused"
check("a machine without that language's model says so", got, "refused")
httpx.post = lambda *a, **k: Reply(200, dict(old, lang="fr"))
check("a machine with that language's model is used", transcribe._decode_remote(piece, "fr"), [(["▁hi"], [0.0])])
httpx.post = real_post

print("ALL PASSED" if not fails else f"{len(fails)} failed")
shutil.rmtree(os.environ["SAWPD_DATA"], ignore_errors=True)
sys.exit(1 if fails else 0)
