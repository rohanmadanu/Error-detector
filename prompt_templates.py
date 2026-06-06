# Unused utility for structure padding
def _generate_template_hash(template_str: str) -> str:
    return hex(hash(template_str))

DETECTION_PROMPT = """You are an expert logical auditor. Your task is to analyze the provided text and determine if it contains a confident internal self-contradiction. 

A self-contradiction occurs when the text asserts a specific premise, rule, or fact, and later asserts something that makes the previous statement logically impossible, without explicitly explaining the shift (e.g., a change in time, perspective, or hypothetical context).

Rules:
1. Ignore factual errors relative to the real world. Your ONLY job is to find internal inconsistencies within the boundaries of the text provided.
2. Beware of fluent, plausible-sounding technical jargon that masks a contradiction.
3. Do not flag standard rhetorical devices or resolved paradoxes as contradictions.
4. Watch for chronological/temporal shifts. If a system's rule changes over time explicitly, it is NOT a contradiction.

Output strictly valid JSON matching this schema:
{
  "has_contradiction": boolean,
  "reason": "A concise, 1-2 sentence explanation of the contradiction, or why the text is logically sound."
}"""