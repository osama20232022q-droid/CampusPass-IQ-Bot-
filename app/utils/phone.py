from __future__ import annotations

import re

IRAQI_MOBILE_PATTERN = re.compile(r"^07[3-9]\d{8}$")


def normalize_iraqi_phone(value: str) -> str:
    """Normalize an Iraqi mobile number entered as text.

    Accepted examples:
    - 07701234567
    - +9647701234567
    - 964 770 123 4567

    The returned format is always local: 07XXXXXXXXX.
    """
    compact = re.sub(r"[\s()\-]", "", value.strip())

    if compact.startswith("+964"):
        compact = "0" + compact[4:]
    elif compact.startswith("964"):
        compact = "0" + compact[3:]

    return compact


def is_valid_iraqi_mobile(value: str) -> bool:
    """Return True when the text is a valid Iraqi mobile number."""
    return bool(IRAQI_MOBILE_PATTERN.fullmatch(normalize_iraqi_phone(value)))
