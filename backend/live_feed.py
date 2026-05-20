from project_state_engine import update_project_state

from company_memory import classify_activity

from dependency_engine import analyze_dependency


def process_activity(activity):

    # Store categorized activity
    classify_activity(activity)

    # Update project intelligence
    project_status = update_project_state(activity)

    # AI dependency analysis
    deps = analyze_dependency(activity)

    return {
        "activity": activity,
        "project_status": project_status,
        "dependencies": deps
    }