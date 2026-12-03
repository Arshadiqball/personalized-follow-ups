# Personalized Follow-ups

A follow-up draft that refuses a contact you have not marked as permitted.

Draft a follow-up only for a contact who is allowed to be contacted, using the last conversation.

## Features

- A contact without permission raises an error.
- The draft names the last topic.
- An empty conversation is rejected.
- The draft is returned to you. It is not sent.

## Quick start

```bash
python personalized_follow_ups.py
python test_personalized_follow_ups.py
```

## Example

```python
from personalized_follow_ups import follow_up
print(follow_up({'email':'a@b.co','permitted':True}, [{'topic':'quote','text':'We sent the website quote'}])['to'])
```

## How it fits together

Permission is a field on the contact, not something inferred from the message. The body quotes the latest turn so the draft stays tied to that conversation.

## Limits

This does not email anyone. Sending stays in your mail tool after a person reviews the draft.

Python 3.11 or newer. The standard library is the only dependency. This repo does not contain API keys, and it does not promise revenue.

## License

MIT
