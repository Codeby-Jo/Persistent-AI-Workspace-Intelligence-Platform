from company_memory import company_memory


def generate_daily_summary():

    summary = []

    # Meetings
    if company_memory["meetings"]:
        summary.append("📅 Meetings:")
        for item in company_memory["meetings"][-3:]:
            summary.append(f"- {item}")

    # Engineering
    if company_memory["engineering"]:
        summary.append("\n💻 Engineering:")
        for item in company_memory["engineering"][-3:]:
            summary.append(f"- {item}")

    # HR
    if company_memory["hr"]:
        summary.append("\n👥 HR:")
        for item in company_memory["hr"][-3:]:
            summary.append(f"- {item}")

    # Marketing
    if company_memory["marketing"]:
        summary.append("\n📢 Marketing:")
        for item in company_memory["marketing"][-3:]:
            summary.append(f"- {item}")

    # Bugs
    if company_memory["bugs"]:
        summary.append("\n🐞 Bugs:")
        for item in company_memory["bugs"][-3:]:
            summary.append(f"- {item}")

    # Announcements
    if company_memory["announcements"]:
        summary.append("\n📣 Announcements:")
        for item in company_memory["announcements"][-3:]:
            summary.append(f"- {item}")

    if not summary:
        return "No organization activity found."

    return "\n".join(summary)