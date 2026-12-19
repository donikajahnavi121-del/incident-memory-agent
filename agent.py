import os
from dotenv import load_dotenv
from groq import Groq
from hindsight_client import Hindsight

load_dotenv()

groq_client = Groq(api_key=os.getenv("GROQ_API_KEY"))
hs_client = Hindsight(
    base_url=os.getenv("HINDSIGHT_BASE_URL", "https://api.hindsight.ai"),
    api_key=os.getenv("HINDSIGHT_API_KEY"),
)

BANK_ID = os.getenv("HINDSIGHT_BANK_ID", "incident-response-agent")
MODEL = "openai/gpt-oss-120b"


def diagnose_without_memory(error_log: str) -> str:
    resp = groq_client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "system",
                "content": "You are an SRE incident response assistant. Give concise troubleshooting steps.",
            },
            {"role": "user", "content": f"Error log:\n{error_log}"},
        ],
    )
    return resp.choices[0].message.content


def diagnose_with_memory(error_log: str) -> tuple[str, str]:
    recalled = hs_client.recall(bank_id=BANK_ID, query=error_log)
    memory_text = "\n".join(
        [getattr(r, "text", str(r)) for r in (getattr(recalled, "results", recalled) or [])]
    )

    system_prompt = (
        "You are an SRE incident response assistant with long-term memory of past outages.\n"
        "Use the RECALLED PAST INCIDENTS below to give a sharp, specific fix. "
        "Cite exact Incident IDs and warn explicitly against any FAILED FIXES.\n\n"
        f"RECALLED PAST INCIDENTS:\n{memory_text}"
    )

    resp = groq_client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": f"New error log:\n{error_log}"},
        ],
    )
    return resp.choices[0].message.content, memory_text


def save_postmortem(incident_text: str) -> None:
    hs_client.retain(bank_id=BANK_ID, content=incident_text)