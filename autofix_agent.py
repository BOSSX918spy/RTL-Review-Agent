from ollama import chat
import re

def fix_rtl(rtl, findings):

    prompt = f"""
You are an expert SystemVerilog engineer.

Fix all lint findings.

Return ONLY SystemVerilog code.

RTL:
{rtl}

Findings:
{findings}
"""

    response = chat(
        model="qwen3:4b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    text = response["message"]["content"]

    text = re.sub(
        r"```systemverilog",
        "",
        text,
        flags=re.IGNORECASE
    )

    text = text.replace(
        "```",
        ""
    )

    return text.strip()