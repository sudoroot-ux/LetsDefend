"""Offline triage of synthetic access-log request targets; not a production detector."""
import re
from urllib.parse import unquote

PATTERNS = {
    'xss_candidate': re.compile(r'<\s*script\b|\bonerror\s*=', re.I),
    'template_candidate': re.compile(r'\{\{[^}]{1,200}\}\}'),
    'crlf_candidate': re.compile(r'[\r\n]'),
}

def classify(target: str) -> list[str]:
    decoded = unquote(target)
    return [label for label, pattern in PATTERNS.items() if pattern.search(decoded)]
