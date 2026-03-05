import re

def extract_info(text):

    

    data = {
    "account_id": "",
    "company_name": "Unknown",
    "business_hours": "Unknown",
    "office_address": "",
    "services_supported": [],
    "emergency_definition": [],
    "emergency_routing_rules": "",
    "non_emergency_routing_rules": "",
    "call_transfer_rules": "",
    "integration_constraints": "",
    "after_hours_flow_summary": "",
    "office_hours_flow_summary": "",
    "questions_or_unknowns": [],
    "notes": ""
}



    # company name
    match = re.search(r"(.*Fire Protection)", text)
    if match:
        data["company_name"] = match.group(1)

    # services
    if re.search(r"sprinkler", text, re.I):
        data["services_supported"].append("Sprinkler Repair")

    if re.search(r"hvac", text, re.I):
        data["services_supported"].append("HVAC Maintenance")

    # business hours
    match = re.search(r"(\d+\s?AM\s?to\s?\d+\s?PM)", text)
    if match:
        data["business_hours"] = match.group(1)

    if data["business_hours"] == "Unknown":
       data["questions_or_unknowns"].append("Business hours not mentioned")

    if data["company_name"] == "Unknown":
       data["questions_or_unknowns"].append("Company name not mentioned")
    return data