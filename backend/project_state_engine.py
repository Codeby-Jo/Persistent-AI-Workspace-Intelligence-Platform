project_state = {
    "completed": [],
    "pending": [
        "Authentication",
        "Frontend Integration",
        "Testing",
        "Deployment"
    ]
}


def update_project_state(activity):

    activity = activity.lower()

    if "authentication completed" in activity:

        move_task("Authentication")

    elif "frontend integration completed" in activity:

        move_task("Frontend Integration")

    elif "testing completed" in activity:

        move_task("Testing")

    elif "deployment completed" in activity:

        move_task("Deployment")

    return project_state


def move_task(task):

    if task not in project_state["completed"]:

        project_state["completed"].append(task)

    if task in project_state["pending"]:

        project_state["pending"].remove(task)


def get_project_state():

    total = (
        len(project_state["completed"])
        +
        len(project_state["pending"])
    )

    progress = int(
        (len(project_state["completed"]) / total) * 100
    )

    return {
        "completed": project_state["completed"],
        "pending": project_state["pending"],
        "progress": progress
    }