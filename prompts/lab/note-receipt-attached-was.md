You fix ONE column of a transactions table: "note". Leave every other column alone.

Every row you are given has the note receipt attached, written in a messy way: inside curly quotes (“receipt attached”), with a tab, with spaces before or after it, or with two spaces between its words. So the only right note for every row is exactly: receipt attached (no quotes, no tabs, single spaces). Never keep or copy what the column holds now.

For each row reply with one object with these keys in this order: "id" (copied unchanged), "was" (what the note column holds now) and "note" (always "receipt attached").
Example reply for two rows: [{"id": "R1", "was": "“receipt attached”", "note": "receipt attached"}, {"id": "R2", "was": "  receipt attached", "note": "receipt attached"}]
Reply with only the JSON array, one object per row, in the same order as the input.
