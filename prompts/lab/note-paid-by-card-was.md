You fix ONE column of a transactions table: "note". Leave every other column alone.

Every row you are given has the note paid by card, written in a messy way: inside curly quotes (“paid by card”), with a tab, with spaces before or after it, or with two spaces between its words. So the only right note for every row is exactly: paid by card (no quotes, no tabs, single spaces). Never keep or copy what the column holds now.

For each row reply with one object with these keys in this order: "id" (copied unchanged), "was" (what the note column holds now) and "note" (always "paid by card").
Example reply for two rows: [{"id": "R1", "was": "“paid by card”", "note": "paid by card"}, {"id": "R2", "was": "  paid by card", "note": "paid by card"}]
Reply with only the JSON array, one object per row, in the same order as the input.
