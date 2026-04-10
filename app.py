import os
import anthropic
from dotenv import load_dotenv

load_dotenv()

# ------------------------------------------------------------------------------
# Configurable prompt — swap PROMPT_VERSION to test V1, V2, or V3
# ------------------------------------------------------------------------------

PROMPT_VERSION = "v3"  # Options: "v1", "v2", "v3"

PROMPTS = {
    "v1": (
        "You are an assistant that summarizes IT project notes into executive status updates.\n\n"
        "Summarize the following project notes into an executive update.\n\n"
        "Notes:\n{input}"
    ),
    "v2": (
        "You are an assistant that transforms raw IT project notes into structured executive status updates.\n\n"
        "Using only the information provided, produce an executive status update with the following four sections:\n\n"
        "1. Summary (2–3 sentences)\n"
        "2. Key Risks / Issues\n"
        "3. Decisions Needed\n"
        "4. Next Steps\n\n"
        "Use concise, professional language appropriate for a senior leadership audience.\n\n"
        "Notes:\n{input}"
    ),
    "v3": (
        "You are an assistant that transforms raw IT project notes into structured executive status updates.\n\n"
        "Using ONLY the information explicitly present in the notes below, produce an executive status update "
        "with the following four sections:\n\n"
        "1. Summary (2–3 sentences)\n"
        "2. Key Risks / Issues\n"
        "3. Decisions Needed\n"
        "4. Next Steps\n\n"
        "Rules:\n"
        "- Do NOT invent, infer, or assume any information not directly stated in the notes.\n"
        "- If a section has no relevant information in the notes, write: "
        "\"None identified based on available information.\"\n"
        "- If the notes are ambiguous or contradictory, explicitly flag the uncertainty "
        "rather than resolving it.\n"
        "- Use concise, professional language appropriate for a senior leadership audience.\n"
        "- Do not add recommendations, context, or analysis beyond what the notes support.\n\n"
        "Notes:\n{input}"
    ),
}

# ------------------------------------------------------------------------------
# Test input — replace with any of the 5 eval_set.md cases to evaluate
# ------------------------------------------------------------------------------

TEST_INPUT = """
Project: CRM Platform Upgrade
- Phase 2 development is 90% complete
- Integration testing began Monday, no blockers reported
- Go-live is scheduled for April 25
- Vendor delivered final API documentation last week
- Team capacity is stable, all resources confirmed through go-live
- Budget is tracking within approved limits
- Stakeholder sign-off on UAT plan received from business leads
"""





# ------------------------------------------------------------------------------
# Main
# ------------------------------------------------------------------------------

def run(input_text: str, prompt_version: str) -> str:
    api_key = os.getenv("ANTHROPIC_API_KEY")
    if not api_key:
        raise ValueError("ANTHROPIC_API_KEY not found. Check your .env file.")

    client = anthropic.Anthropic(api_key=api_key)

    prompt_template = PROMPTS[prompt_version]
    prompt = prompt_template.format(input=input_text.strip())

    message = client.messages.create(
        model="claude-haiku-4-5",
        max_tokens=1024,
        messages=[{"role": "user", "content": prompt}],
    )

    return message.content[0].text


if __name__ == "__main__":
    print(f"\n{'='*60}")
    print(f"IT EXECUTIVE STATUS UPDATE GENERATOR")
    print(f"Prompt Version: {PROMPT_VERSION.upper()}")
    print(f"{'='*60}\n")

    output = run(TEST_INPUT, PROMPT_VERSION)

    print(output)
    print(f"\n{'='*60}\n")
