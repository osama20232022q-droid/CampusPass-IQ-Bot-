from __future__ import annotations

import re
from datetime import datetime
from html import escape
from zoneinfo import ZoneInfo

IRAQI_MOBILE_RE = re.compile(r"^07[3-9]\d{8}$")
ARABIC_NAME_RE = re.compile(r"^[\u0600-\u06FF\s'-]+$")


def normalize_phone(value: str) -> str | None:
    digits = re.sub(r"\D", "", value)
    if digits.startswith("00964"):
        digits = "0" + digits[5:]
    elif digits.startswith("964"):
        digits = "0" + digits[3:]
    if IRAQI_MOBILE_RE.fullmatch(digits):
        return digits
    return None


def validate_full_name(value: str) -> str | None:
    cleaned = " ".join(value.strip().split())
    parts = cleaned.split()
    if not 3 <= len(parts) <= 7:
        return None
    if len(cleaned) > 180 or not ARABIC_NAME_RE.fullmatch(cleaned):
        return None
    if any(len(part) < 2 for part in parts):
        return None
    if len(set(parts)) == 1:
        return None
    return cleaned


def safe(value: str | None) -> str:
    return escape(value or "غير مسجل")


def now_text(timezone: str) -> str:
    return datetime.now(ZoneInfo(timezone)).strftime("%Y-%m-%d %H:%M")
