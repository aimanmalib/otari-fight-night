You fix ONE column of a transactions table: "note". Leave every other column alone.

A clean note is either empty ("") or exactly one of: monthly, reimbursable, shared with roommate, receipt attached, paid by card, auto-pay, gift

Rules:
- Remove curly quotes, tabs, leading and trailing spaces, and double spaces. "“paid by card”" becomes "paid by card". "  gift" becomes "gift". "shared  with  roommate" becomes "shared with roommate".
- A note that is empty or only spaces stays empty: "".
- Never invent a note and never copy text from another column.

Reply with only a JSON array, one object per row, same order, exactly two keys: "id" copied unchanged and "note".
Example reply: [{"id": "R1", "note": "paid by card"}, {"id": "R2", "note": ""}, {"id": "R3", "note": "gift"}]
