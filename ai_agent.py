from ollama import chat


def explain_findings(findings):

    if not findings:
        return "No lint findings detected."

    prompt = f"""
You are a SystemVerilog lint expert.

Explain the following Verilator findings.

Findings:
{findings}

For each finding provide:

1. Cause
2. Fix

Keep the answer concise.
"""

    response = chat(
        model="qwen3:4b",
        messages=[
            {
                "role": "system",
                "content": """
You are a senior RTL engineer.

Be concise.
Do not show reasoning.
Do not show chain of thought.
Give only the final answer.
"""
            },
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"]