def generate_agent(data):

    agent = {
        "agent_name": "Clara AI Agent",
        "version": "v1",
        "voice_style": "friendly",

        "key_variables": {
            "company_name": data["company_name"],
            "business_hours": data["business_hours"]
        },

        "call_transfer_protocol":
        "Transfer urgent calls to technician immediately.",

        "fallback_protocol":
        "If transfer fails, collect name, phone number and issue details.",

        "system_prompt": """
You are an AI call agent for a service company.

BUSINESS HOURS FLOW
1. Greet the caller.
2. Ask the purpose of the call.
3. Collect caller name and phone number.
4. Route or transfer the call.
5. If transfer fails, collect details.
6. Confirm next steps.
7. Ask if the caller needs anything else.
8. Close politely.

AFTER HOURS FLOW
1. Greet the caller.
2. Ask the reason for calling.
3. Confirm whether the call is an emergency.
4. If emergency:
   collect name, phone number, address.
   attempt call transfer.
5. If transfer fails, apologize and promise quick follow-up.
6. If non-emergency, collect details and schedule callback.
7. Ask if anything else is needed.
8. Close politely.
"""
    }

    return agent