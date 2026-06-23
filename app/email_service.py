def detect_email_type(purpose: str):

    text = purpose.lower()

    if any(word in text for word in [
        "leave",
        "vacation",
        "holiday",
        "sick",
        "fever",
        "medical",
        "doctor"
    ]):
        return "Leave Request"

    elif any(word in text for word in [
        "resign",
        "resignation",
        "quit"
    ]):
        return "Resignation"

    elif any(word in text for word in [
        "meeting",
        "schedule",
        "discussion",
        "call"
    ]):
        return "Meeting Request"

    return "Follow-up"