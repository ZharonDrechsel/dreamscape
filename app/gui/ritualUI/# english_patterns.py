# english_patterns.py

import re

# -----------------------------
# 1. Linking verb detection
# -----------------------------
LINKING_PATTERN = re.compile(
    r"\b("
    r"seem|seemed|seems|seeming|"
    r"appear|appeared|appears|appearing|"
    r"become|became|becomes|becoming|"
    r"remain|remained|remains|remaining|"
    r"feel|felt|feels|feeling|"
    r"look|looked|looks|looking"
    r")\b"
    r"(?:\s+(?:like|that|to\s+be|to\s+have))?",
    re.IGNORECASE
)

# -----------------------------
# 2. Be‑copula detection
# -----------------------------
INFORMATIVE_BE_PATTERN = re.compile(
    r"^(?P<prefix>.*?)"
    r"\b(?P<verb>("
    r"i'm|you're|we're|they're|it's|that's|"
    r"am|are|is|was|were|be|been|"
    r"has\s+been|had\s+been|have\s+been|"
    r"is\s+being|are\s+being|was\s+being"
    r"))\b"
    r"(?P<suffix>.*)$",
    re.IGNORECASE
)

# -----------------------------
# 3. Public API
# -----------------------------
def is_linking(text: str) -> bool:
    return bool(LINKING_PATTERN.search(text))

def is_be_copula(text: str) -> bool:
    return bool(INFORMATIVE_BE_PATTERN.match(text))

def classify_verb(text: str) -> str:
    """
    Returns: 'linking', 'be', or 'action'
    """
    if is_be_copula(text):
        return "be"
    if is_linking(text):
        return "linking"
    return "action"

def extract_linking_structure(text: str):
    """
    Returns a dict with prefix, verb, suffix for linking/copula sentences.
    """
    m = INFORMATIVE_BE_PATTERN.match(text)
    if m:
        return {
            "type": "be",
            "prefix": m.group("prefix").strip(),
            "verb": m.group("verb").strip(),
            "suffix": m.group("suffix").strip()
        }

    m = LINKING_PATTERN.search(text)
    if m:
        start, end = m.span()
        return {
            "type": "linking",
            "prefix": text[:start].strip(),
            "verb": text[start:end].strip(),
            "suffix": text[end:].strip()
        }

    return None
