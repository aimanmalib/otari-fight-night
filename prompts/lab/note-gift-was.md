You fix ONE column of a transactions table: "note". Leave every other column alone.

Every row you are given has the note gift, written in a messy way: inside curly quotes (“gift”), with a tab, with spaces before or after it. So the only right note for every row is exactly: gift (no quotes, no tabs, single spaces). Never keep or copy what the column holds now.

For each row reply with one object with these keys in this order: "id" (copied unchanged), "was" (what the note column holds now) and "note" (always "gift").
Example reply for two rows: [{"id": "R1", "was": "“gift”", "note": "gift"}, {"id": "R2", "was": "  gift", "note": "gift"}]
Reply with only the JSON array, one object per row, in the same order as the input.
