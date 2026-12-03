"""Draft a follow-up for a permitted contact."""
from __future__ import annotations

def follow_up(contact: dict, conversation: list[dict]) -> dict:
    if not contact.get("permitted"):
        raise PermissionError("contact is not permitted")
    if not contact.get("email"):
        raise ValueError("contact needs an email")
    if not conversation:
        raise ValueError("conversation is empty")
    last = conversation[-1]
    if not last.get("topic") or not last.get("text"):
        raise ValueError("the last turn needs a topic and text")
    body = f"Following up on {last['topic']}: {last['text'][:120]}"
    return {"to": contact["email"], "subject": f"Following up on {last['topic']}", "body": body}

def main() -> None:
    draft = follow_up({"email": "a@b.co", "permitted": True}, [{"topic": "quote", "text": "Website quote"}])
    print(draft["subject"])

if __name__ == "__main__":
    main()
