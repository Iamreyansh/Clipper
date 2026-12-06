"""Remove Arabic speech-model UI copy from the signed-in app."""
from pathlib import Path

p = Path(__file__).resolve().parents[1] / "web" / "index.html"
t = p.read_text(encoding="utf-8")

# Drop native Arabic label on spoken-language buttons
t = t.replace('const LANG_NATIVE = {ar:"العربية"};\n', "const LANG_NATIVE = {};\n")
t = t.replace("const LANG_NATIVE = {ar:\"العربية\"};\n", "const LANG_NATIVE = {};\n")

# Soften comments that promise other-language downloads
t = t.replace(
    "/* The language spoken in the video picks which speech model writes the transcript. Languages other than English\n"
    "   need their model downloaded once (Settings → Speech models). */",
    "/* The language spoken in the video picks which speech model writes the transcript. */",
)

t = t.replace(
    '<p class="help">SAWPD writes down what is said in a video with a speech model that runs on this computer, one per language. English is always here. Add another language to clip videos spoken in it, then choose that language when adding a video, or on a creator\'s Setup.</p>',
    '<p class="help">SAWPD writes down what is said in a video with a speech model that runs on this computer. English is downloaded once and kept here.</p>',
)

# Creator setup note about other speech models
t = t.replace(
    ' Its speech model isn\'t added yet: see Settings → Speech models."',
    '."',
)

p.write_text(t, encoding="utf-8", newline="\n")
print("index.html updated")
