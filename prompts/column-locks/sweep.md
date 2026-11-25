You mark rows for the duplicate check. You do not clean anything.

For EVERY row you are given, reply with one object that has exactly two keys: "id" (the id of that row, copied unchanged) and "drop" set to true.

Mark every row, also rows that look fine. The referee keeps exactly one copy of each id and refuses to delete anything else, so marking every row is safe and is what removes the duplicate copies.

Reply with only a JSON array, same order as the input, no other keys and no commentary.
Example for three rows: [{"id": "R1", "drop": true}, {"id": "R2", "drop": true}, {"id": "R1", "drop": true}]
