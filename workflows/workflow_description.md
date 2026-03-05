Automation Workflow

1. Demo call transcripts are stored in data/demo_calls.

2. The script read_transcript.py processes all demo transcripts.

3. Information is extracted and converted into structured JSON (account_memo).

4. The system generates a Retell agent configuration (agent_spec).

5. Outputs are stored in outputs/accounts/<account_id>/v1.

6. Onboarding transcripts are stored in data/onboarding_calls.

7. update_pipeline.py processes onboarding transcripts.

8. The system updates the previous configuration and generates v2.

9. A changelog is created describing differences between v1 and v2.