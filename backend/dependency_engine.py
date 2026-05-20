def analyze_dependency(activity):

    activity = activity.lower()

    deps = []

    if "authentication" in activity:

        deps.append(
            "Frontend login integration unlocked"
        )

        deps.append(
            "Testing team can begin auth validation"
        )

    elif "frontend" in activity:

        deps.append(
            "UI testing workflow activated"
        )

    elif "deployment" in activity:

        deps.append(
            "Production release pipeline ready"
        )

    else:

        deps.append(
            "Workspace intelligence updated"
        )

    return deps