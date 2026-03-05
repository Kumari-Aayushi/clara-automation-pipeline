import os
from extract_info import extract_info
from save_json import save_json
from generate_agent import generate_agent

folder = "data/demo_calls"

account_number = 1
processed_accounts = 0

for file in os.listdir(folder):
    


    path = os.path.join(folder, file)

    with open(path, "r") as f:
        text = f.read()

    info = extract_info(text)
    info["account_id"] = f"account_{account_number}"
    
    agent = generate_agent(info)

    

    account_folder = f"outputs/accounts/account_{account_number}/v1"

    os.makedirs(account_folder, exist_ok=True)

    save_json(info, account_folder + "/account_memo.json")
    save_json(agent, account_folder + "/agent_spec.json")
    print("Files created successfully!")

    account_number += 1

    processed_accounts += 1

    print("\nPipeline completed successfully!")
    print(f"Total demo accounts processed: {processed_accounts}")