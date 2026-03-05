def update_agent(old_data, new_text):

    if "8 AM to 6 PM" in new_text:
        old_data["business_hours"] = "8 AM - 6 PM"

    return old_data