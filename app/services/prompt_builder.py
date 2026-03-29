def build_prompt(name, texts, image_count):

    combined_text = "\n".join(texts)

    image_tokens = ""
    for _ in range(image_count):
        image_tokens += "<image>\n"

    prompt = f"""
You are an expert medical AI assistant.

Analyze the patient information carefully.

Patient Name: {name}

Medical Reports:
{combined_text}

Medical Images:
{image_tokens}

Return ONLY a valid JSON response with the structure below.

{{
  "patient_name": "{name}",
  "observations": [],
  "abnormalities": [],
  "possible_conditions": [],
  "risk_level": "",
  "recommended_tests": [],
  "recommended_follow_up": [],
  "confidence": ""
}}

Rules:
- Observations must be short bullet insights
- Do NOT generate paragraphs
- Do NOT add explanations outside JSON
- If information is insufficient, say "Unknown"
"""

    return prompt