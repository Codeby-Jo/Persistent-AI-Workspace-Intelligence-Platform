meetings = []


def add_meeting(title, notes):

    meeting = {
        "title": title,
        "notes": notes
    }

    meetings.append(meeting)

    return meeting


def get_meetings():

    return meetings