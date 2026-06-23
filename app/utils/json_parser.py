import json
import re


def extract_json(text: str):
    """
    Extracts JSON safely from LLM output.
    """

    if not text:
        raise ValueError("Empty LLM response")

    try:
        return json.loads(text)
    except:
        pass

    # Try extracting JSON block
    match = re.search(r"\{.*\}", text, re.DOTALL)
    if match:
        try:
            return json.loads(match.group())
        except:
            pass

    raise ValueError(f"Invalid JSON output from LLM:\n{text}")