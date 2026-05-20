company_memory = {
    "engineering": [],
    "meetings": [],
    "hr": [],
    "marketing": [],
    "bugs": [],
    "announcements": [],
    "general": []
}


def classify_activity(activity):

    text = activity.lower()

    if "[meeting]" in text:

        company_memory["meetings"].append(activity)

    elif "[hr]" in text:

        company_memory["hr"].append(activity)

    elif "[marketing]" in text:

        company_memory["marketing"].append(activity)

    elif "[bug]" in text:

        company_memory["bugs"].append(activity)

    elif "[announcement]" in text:

        company_memory["announcements"].append(activity)

    elif "[engineering]" in text:

        company_memory["engineering"].append(activity)

    else:

        company_memory["general"].append(activity)


def get_full_context():

    context = ""

    for category, items in company_memory.items():

        context += f"\n\n{category.upper()}:\n"

        for item in items:

            context += f"- {item}\n"

    return context