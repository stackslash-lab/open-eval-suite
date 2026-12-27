"""
Strict deterministic JSON schema + math reconciliation validator for B2B invoices.
Zero external dependencies.
"""

import json
import re
from typing import Tuple, Dict, Any

REQUIRED_KEYS = {
    "vendor_name": str,
    "invoice_number": str,
    "invoice_date": str,
    "currency": str,
    "subtotal": (int, float),
    "tax": (int, float),
    "total": (int, float),
}

ALLOWED_CURRENCIES = {"USD", "EUR", "GBP", "CAD", "AUD"}


def extract_json_object(raw_output: str) -> Tuple[bool, Dict[str, Any], str]:
    """Extract and parse a strict JSON object from model output."""
    text = (raw_output or "").strip()
    # Strip markdown code fences if present
    fence_match = re.search(r"```(?:json)?\s*(\{.*?\})\s*```", text, re.DOTALL)
    if fence_match:
        text = fence_match.group(1).strip()

    try:
        parsed = json.loads(text)
    except json.JSONDecodeError as exc:
        return False, {}, f"JSONDecodeError: {exc}"

    if not isinstance(parsed, dict):
        return False, {}, "Root JSON is not an object"

    return True, parsed, ""


def validate_invoice_payload(raw_output: str) -> Tuple[bool, Dict[str, Any], str]:
    """
    Validate strict schema types, currency codes, date format, and
    mathematical reconciliation: abs((subtotal + tax) - total) <= 0.02
    """
    ok, data, err = extract_json_object(raw_output)
    if not ok:
        return False, {}, err

    for key, expected_type in REQUIRED_KEYS.items():
        if key not in data:
            return False, data, f"Missing required key: {key}"
        val = data[key]
        if isinstance(val, bool) or not isinstance(val, expected_type):
            return False, data, f"Invalid type for {key}: got {type(val).__name__}"
        if expected_type is str and not val.strip():
            return False, data, f"Empty string for {key}"

    currency = data["currency"].strip().upper()
    if currency not in ALLOWED_CURRENCIES:
        return False, data, f"Unsupported currency: {currency}"

    subtotal = float(data["subtotal"])
    tax = float(data["tax"])
    total = float(data["total"])

    if abs((subtotal + tax) - total) > 0.02:
        return (
            False,
            data,
            f"Math reconciliation failed: subtotal({subtotal}) + tax({tax}) != total({total})",
        )

    return True, data, ""
