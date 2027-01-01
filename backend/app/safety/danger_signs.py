"""
Clinical danger-sign rules — PLACEHOLDER.

These rules are placeholders for initial development only. They must be
reviewed and approved by qualified clinicians before any real-world use.
Do NOT present these as clinically validated medical advice.
"""

# Placeholder list of potential danger-sign keywords (NOT clinically validated).
# Replace with clinician-approved rules before production use.
PLACEHOLDER_DANGER_SIGNS = [
    "severe bleeding",
    "heavy bleeding",
    "severe abdominal pain",
    "severe belly pain",
    "high fever",
    "difficulty breathing",
    "shortness of breath",
    "severe headache",
    "blurred vision",
    "vision changes",
    "reduced fetal movement",
    "no fetal movement",
    "seizure",
    "convulsion",
]


def check_danger_signs(text: str) -> list:
    """
    Scan text for placeholder danger-sign keywords.

    Args:
        text: The user's message or extracted information.

    Returns:
        A list of matched danger-sign strings. Empty list if none found.

    Note:
        This is a simple keyword-based placeholder and should be replaced with
        clinician-approved clinical decision logic.
    """
    if not text:
        return []

    text_lower = text.lower()
    found = [sign for sign in PLACEHOLDER_DANGER_SIGNS if sign in text_lower]
    return found
