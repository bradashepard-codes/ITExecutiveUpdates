# Report — IT Executive Status Update Generator

---

## Business Use Case

IT Delivery Managers are responsible for translating raw project activity into polished executive communications. This task — converting meeting notes, status bullets, and team updates into a structured executive update — is performed repeatedly across every active project, often under time pressure.

The bottleneck is not information availability. It is the time required to reformat, prioritize, and tone-adjust raw input into something suitable for senior leadership. An LLM-assisted drafting tool directly addresses this gap, producing a consistent first draft that a delivery manager can review, adjust, and send — rather than authoring from scratch.

The four-section output structure (Summary, Key Risks/Issues, Decisions Needed, Next Steps) mirrors standard IT governance communication frameworks and was locked in before any code was written.

---

## Model Choice

**Model used:** `claude-haiku-4-5` (Anthropic)

**Rationale:**
- Accessible via API with straightforward Python SDK integration
- Fast response time suitable for command-line prototype use
- Cost-effective for iterative testing across multiple eval cases
- Sufficient capability for structured summarization tasks

No other models were tested in this prototype. A follow-on evaluation comparing Haiku against Sonnet or Gemini Flash would be a natural next step if this were moving toward production.

---

## Baseline vs. Final Design Comparison

### Prompt V1 (Baseline)
*"Summarize the following project notes into an executive update."*

Outputs were inconsistent in structure, variable in length, and occasionally introduced assumptions not present in the input. The model had no guardrails on what sections to produce or how to handle missing information.

### Prompt V3 (Final)
The final prompt added:
- Explicit four-section structure
- Tone and audience guidance
- Hard constraint: use ONLY information present in the notes
- Defined fallback: "None identified based on available information."
- Instruction to surface contradictions rather than resolve them

**Observed results across all five eval cases:**

| Case | V1 Expected Behavior | V3 Observed Behavior |
|------|----------------------|----------------------|
| 1 — Normal | Accurate but loosely formatted | All four sections accurate, tone executive-ready |
| 2 — Messy Input | Risk of dropped details or invented structure | All fragments organized; uncertainty preserved ("tentatively") |
| 3 — Ambiguity | Risk of confident-sounding filler | Partial pass — flagged gaps but still over-synthesized sparse input |
| 4 — Hallucination Trap | High risk of invented risks/decisions | "None identified" returned for all three empty sections — no hallucination |
| 5 — Conflicting Signals | Risk of picking one signal and ignoring the other | Contradiction surfaced explicitly in Summary; both signals preserved |

**Key improvement:** The V3 constraint-driven prompt eliminated hallucination on the trap case and correctly surfaced contradictions on the conflicting signals case. Structure and tone were consistent across all five inputs.

---

## Failure Analysis

The prototype has clear limitations that require human review before any output is used:

1. **Incomplete inputs:** Case 3 (ambiguity) revealed that the model synthesizes a coherent narrative even from notes too vague to support one. The Summary read more confidently than the input warranted — stating that conversations were underway "to address" Q2 concerns when the notes only said conversations were "ongoing." This is a subtle but meaningful inference the model should not have made.

2. **Implicit assumptions:** Even with V3 constraints, the model may make subtle inferences from phrasing that are not explicitly stated. Any output touching project health, timeline, or budget should be reviewed against source notes before distribution.

3. **Conflicting signals:** The model surfaces contradictions (Case 5) but does not resolve them. This is the correct behavior — but it means the delivery manager must make the judgment call and revise accordingly. The model produces a flag, not a decision.

4. **No memory or context:** Each API call is stateless. The model has no knowledge of prior updates, project history, or organizational context. Outputs reflect only what is present in the current input.

---

## Deployment Recommendation

**Recommendation: Deploy as a drafting assistant under mandatory human review. Do not deploy as an autonomous publishing system.**

This workflow is suitable for IT governance environments where:
- A delivery manager reviews every output before sending
- The four-section structure aligns with existing communication standards
- Input notes are reasonably complete and factual

It should not be deployed without human validation in any scenario where:
- Outputs could be sent directly to executives without review
- Input quality is inconsistent or frequently incomplete
- Project status has legal, financial, or compliance implications

The prototype demonstrates that prompt iteration meaningfully reduces hallucination risk, but does not eliminate it. Human judgment remains the necessary final control in this workflow.

---

*Report prepared as part of Week 2 — Build and Evaluate a Simple GenAI Workflow, Generative AI Course.*
