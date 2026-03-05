def create_changelog(v1, v2):

    changes = []

    for key in v1:

        if v1[key] != v2[key]:

            change_text = f"{key} changed from {v1[key]} to {v2[key]}"

            changes.append(change_text)

    return changes