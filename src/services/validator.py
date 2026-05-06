import json
import re

def clean_json(response_text: str):
    match = re.search(r'\{.*\}', response_text, re.DOTALL)
    if not match:
        return None

    try:
        return json.loads(match.group(0))
    except:
        return None