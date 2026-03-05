# Clara Answers Automation Pipeline

## Overview

This project implements a **zero-cost automation pipeline** that converts demo call transcripts into structured Retell AI voice agent configurations and updates them after onboarding calls.

The goal is to simulate how **Clara Answers** transforms real customer conversations into operational AI call agents used by service trade companies such as HVAC providers, fire protection contractors, and maintenance companies.

The system automatically:

- Extracts structured business information from demo call transcripts  
- Generates a **preliminary Retell agent configuration (v1)**  
- Processes onboarding transcripts to update the configuration  
- Generates an **updated agent configuration (v2)**  
- Creates a **changelog showing differences between versions**

The entire pipeline runs locally using **free tools only**, satisfying the zero-cost constraint of the assignment.

---

# Demo Video

**Loom Demo Video**

https://www.loom.com/share/5d3d9de43294463fa20c7b070a55f6a6

This video demonstrates:

- Running the demo call pipeline  
- Generating the **v1 agent configuration**  
- Processing onboarding updates  
- Generating the **v2 agent configuration**  
- Showing the **changes between v1 and v2**

---

# GitHub Repository

**Project Repository**

https://github.com/Kumari-Aayushi/clara-automation-pipeline

The repository contains:

- All pipeline scripts  
- Sample dataset structure  
- Generated outputs  
- Workflow description  
- Complete documentation  

---

# System Architecture

            +----------------------+
            |   Demo Call Files    |
            |  data/demo_calls     |
            +----------+-----------+
                       |
                       v
            +----------------------+
            |  read_transcript.py  |
            | Extract Information  |
            +----------+-----------+
                       |
                       v
            +----------------------+
            |   Account Memo JSON  |
            |  account_memo.json   |
            +----------+-----------+
                       |
                       v
            +----------------------+
            |  generate_agent.py   |
            |  Agent Draft (v1)    |
            +----------+-----------+
                       |
                       v
        +--------------------------------+
        | outputs/accounts/account_x/v1  |
        | account_memo.json              |
        | agent_spec.json                |
        +--------------------------------+

After onboarding

            +------------------------+
            | onboarding transcripts |
            | data/onboarding_calls  |
            +-----------+------------+
                        |
                        v
            +-----------------------+
            | update_pipeline.py    |
            | update_agent.py       |
            +-----------+-----------+
                        |
                        v
        +--------------------------------+
        | outputs/accounts/account_x/v2  |
        | updated agent configuration    |
        +---------------+----------------+
                        |
                        v
            +-----------------------+
            | create_changelog.py   |
            +-----------------------+

Final Outputs
v1 → Demo configuration
v2 → Updated configuration
changes.md → Difference log


---

# Project Structure


clara-automation
│
├── data
│ ├── demo_calls
│ └── onboarding_calls
│
├── outputs
│ └── accounts
│ └── account_1
│ ├── v1
│ │ ├── account_memo.json
│ │ └── agent_spec.json
│ │
│ ├── v2
│ │ ├── account_memo.json
│ │ └── agent_spec.json
│ │
│ └── changes.md
│
├── scripts
│ ├── extract_info.py
│ ├── generate_agent.py
│ ├── save_json.py
│ ├── update_agent.py
│ └── create_changelog.py
│
├── workflows
│ └── workflow_description.md
│
├── read_transcript.py
├── update_pipeline.py
└── README.md


---

# Pipeline Description

## Pipeline A — Demo Call → Preliminary Agent

**Input**

Demo call transcript

**Process**

1. Transcript ingestion  
2. Information extraction  
3. Structured account memo generation  
4. Retell agent draft generation  

**Output**

- `account_memo.json`
- `agent_spec.json`

Stored in:


outputs/accounts/<account_id>/v1


---

## Pipeline B — Onboarding → Agent Update

**Input**

Onboarding call transcript

**Process**

1. Load previous account configuration  
2. Extract updated operational information  
3. Update account memo  
4. Generate updated Retell agent configuration  
5. Create change log  

**Output**

- `account_memo.json` (v2)
- `agent_spec.json` (v2)
- `changes.md`

Stored in:


outputs/accounts/<account_id>/v2


---

# Account Memo Schema

Each account memo contains structured operational data extracted from transcripts.

Example fields:


account_id
company_name
business_hours
office_address
services_supported
emergency_definition
emergency_routing_rules
non_emergency_routing_rules
call_transfer_rules
integration_constraints
after_hours_flow_summary
office_hours_flow_summary
questions_or_unknowns
notes


If information is missing, it is placed in:


questions_or_unknowns


to avoid hallucination.

---

# Retell Agent Draft Specification

The generated agent configuration includes:


agent_name
voice_style
version
system_prompt
key_variables
call_transfer_protocol
fallback_protocol


The prompt contains both:

- **Business hours call flow**
- **After-hours emergency handling**

---

# Prompt Logic

## Business Hours Flow

1. Greet caller  
2. Ask purpose of the call  
3. Collect caller name and phone number  
4. Route or transfer call  
5. If transfer fails, collect details  
6. Confirm next steps  
7. Ask if anything else is needed  
8. Close call politely  

---

## After Hours Flow

1. Greet caller  
2. Ask reason for call  
3. Confirm if it is an emergency  

If emergency:

- collect name  
- collect phone number  
- collect address  
- attempt transfer  

If transfer fails:

- apologize and promise follow-up  

If non-emergency:

- collect details for next business day  

Then:

- Ask if anything else is needed  
- Close call politely  

---

# How to Run the Pipeline

## Step 1 — Add Demo Call Transcripts

Place demo transcripts in:


data/demo_calls


Example:


demo1.txt
demo2.txt
demo3.txt


---

## Step 2 — Generate Preliminary Agents

Run:


python scripts/read_transcript.py


This generates:


account_memo.json
agent_spec.json


in:


outputs/accounts/<account_id>/v1


---

## Step 3 — Add Onboarding Transcripts

Place onboarding transcripts in:


data/onboarding_calls


---

## Step 4 — Update Agent Configuration

Run:


python update_pipeline.py


This generates:


v2/account_memo.json
v2/agent_spec.json
changes.md


---

# Output Example


outputs/accounts/account_1

v1/
account_memo.json
agent_spec.json

v2/
account_memo.json
agent_spec.json

changes.md


---

# Zero-Cost Constraint

This project satisfies the assignment's **zero-cost requirement** by using:

- Python
- Rule-based extraction
- Local file storage
- No paid APIs

No external paid services or credits are used.

---

# Limitations

The current extraction approach uses rule-based pattern matching and may not capture all variations in natural language.

In production environments, this would typically be replaced by:

- Local open-source LLMs  
- Advanced NLP extraction pipelines  
- Speech-to-text transcription for audio inputs  

---

# Future Improvements

- Integrate open-source speech-to-text (Whisper) for audio recordings  
- Connect directly to Retell API for automated agent deployment  
- Add UI dashboard to visualize account configurations  
- Improve extraction accuracy with NLP models  
- Implement automated diff viewer for configuration changes  

---

# Author

**Aayushi Kumari**  
B.Tech Computer Science and Engineering  
Birla Institute of Technology Mesra
