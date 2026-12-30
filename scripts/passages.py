"""Find reader-visible passages and the references displayed beside them."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
# The promoted book carries just the fields required to render the references.
REFERENCES = ROOT / ("references" if (ROOT / "release.json").is_file() else "review")

DESTINATION = r'\]\((?:[^()\s]|\([^()\n]*\))*\)'
NON_PROSE = re.compile(DESTINATION + r'|</?[a-zA-Z][\w-]*(?:\s+[^>]*?)?/?>|\{#[^}\s]+\}')


def cue_positions(text, cue):
    """Ignore dates and phrases that occur only in markup, such as file names."""
    if not cue or cue not in text:
        return []
    visible = NON_PROSE.sub(lambda m: ' ' * len(m[0]), text)
    return [m.span() for m in re.finditer(re.escape(cue), text)
            if visible[m.start():m.end()].strip()]
