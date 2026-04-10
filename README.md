# IT Executive Status Update Generator

## Overview

This prototype uses a large language model (LLM) to transform raw IT project notes into structured executive status updates. It is built as part of a Generative AI course assignment (Week 2: Build and Evaluate a Simple GenAI Workflow).

---

## Business Workflow

**Workflow:** IT Project Status Update Generation

**User:** IT Delivery Manager preparing executive-level project communications

**Input:** Raw, unstructured IT project notes (bullet points, meeting notes, fragmented updates)

**Output:** A structured executive status update with four sections:
1. Summary (2–3 sentences)
2. Key Risks / Issues
3. Decisions Needed
4. Next Steps

**Why automate this:**
IT Delivery Managers spend significant time reformatting raw project notes into polished executive updates. This task is repetitive, time-sensitive, and follows a consistent structure — making it a strong candidate for LLM-assisted drafting. The goal is not to replace human judgment, but to produce a reliable first draft that a delivery manager can review and refine in minutes rather than building from scratch.

---

## Setup Instructions

### Prerequisites
- Python 3.10+
- An Anthropic API key ([console.anthropic.com](https://console.anthropic.com))

### Installation

```bash
git clone https://github.com/bradashepard-codes/ITExecutiveUpdates.git
cd ITExecutiveUpdates
python3 -m venv venv
source venv/bin/activate
pip install anthropic python-dotenv
```

### Configuration

Create a `.env` file in the project root:

```
ANTHROPIC_API_KEY=your_key_here
```

### Running the App

```bash
python3 app.py
```

Output will be printed to the terminal in structured sections.

---

## Repository Structure

```
ITExecutiveUpdates/
├─ README.md
├─ app.py
├─ prompts.md
├─ eval_set.md
└─ report.md
```

---

## Model

This prototype uses Anthropic's Claude API (`claude-haiku-4-5`).

---

## Walkthrough Video

[Watch the walkthrough on YouTube](https://youtu.be/UWBYJFclRSo)

---

## Assignment

Week 2 — Build and Evaluate a Simple GenAI Workflow
Generative AI Course
