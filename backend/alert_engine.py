def detect_alerts(activity):

    text = activity.lower()

    alerts = []

    # =========================
    # Critical Production Issues
    # =========================

    if (
        "crash" in text or
        "production down" in text or
        "server failed" in text or
        "deployment failed" in text
    ):

        alerts.append(
            "🚨 Critical production issue detected"
        )

    # =========================
    # Team Blockers
    # =========================

    if (
        "blocked" in text or
        "waiting" in text or
        "dependency issue" in text
    ):

        alerts.append(
            "⚠ Team blocker detected"
        )

    # =========================
    # Deadline Risks
    # =========================

    if (
        "deadline" in text or
        "delayed" in text or
        "missed timeline" in text or
        "running late" in text
    ):

        alerts.append(
            "⏰ Deadline risk detected"
        )

    # =========================
    # Urgent Tasks
    # =========================

    if (
        "urgent" in text or
        "high priority" in text or
        "immediate fix" in text
    ):

        alerts.append(
            "🔥 High priority task detected"
        )

    # =========================
    # Client Escalations
    # =========================

    if (
        "client unhappy" in text or
        "client escalation" in text or
        "client complaint" in text or
        "customer issue" in text
    ):

        alerts.append(
            "📞 Client escalation detected"
        )

    # =========================
    # Security Issues
    # =========================

    if (
        "security issue" in text or
        "data leak" in text or
        "unauthorized access" in text or
        "breach" in text
    ):

        alerts.append(
            "🔒 Security threat detected"
        )

    # =========================
    # Performance Issues
    # =========================

    if (
        "slow" in text or
        "performance issue" in text or
        "latency" in text
    ):

        alerts.append(
            "📉 Performance degradation detected"
        )

    # =========================
    # HR Escalations
    # =========================

    if (
        "employee issue" in text or
        "hr escalation" in text or
        "policy violation" in text
    ):

        alerts.append(
            "👥 HR escalation detected"
        )

    # =========================
    # Marketing Risks
    # =========================

    if (
        "campaign failed" in text or
        "low engagement" in text or
        "marketing issue" in text
    ):

        alerts.append(
            "📢 Marketing performance issue detected"
        )

    return alerts