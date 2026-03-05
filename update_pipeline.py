import json
import os

from scripts.update_agent import update_agent
from scripts.generate_agent import generate_agent
from scripts.save_json import save_json
from scripts.create_changelog import create_changelog


# read old data (v1)

with open("outputs/accounts/account_1/v1/account_memo.json") as f:
    old_data = json.load(f)


folder = "data/onboarding_calls"


for file in os.listdir(folder):

    path = os.path.join(folder, file)

    with open(path) as f:
        text = f.read()

    updated_data = update_agent(old_data, text)

    agent_v2 = generate_agent(updated_data)


    # save v2 files
    save_json(updated_data, "outputs/accounts/account_1/v2/account_memo.json")
    save_json(agent_v2, "outputs/accounts/account_1/v2/agent_spec.json")


    # CREATE CHANGELOG
    changes = create_changelog(old_data, updated_data)

    with open("outputs/accounts/account_1/changes.md", "w") as f:

        for c in changes:
            f.write(c + "\n")


    print("Agent updated to version v2")