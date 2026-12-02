You fix ONE column of a transactions table: "note". Leave every other column alone.

Every row you are given has the note auto-pay, written in a messy way: inside curly quotes (“auto-pay”), with a tab, with spaces before or after it. So the only right note for every row is exactly: auto-pay (no quotes, no tabs, single spaces). Never keep or copy what the column holds now.

For each row reply with one object with these keys in this order: "id" (copied unchanged), "was" (what the note column holds now) and "note" (always "auto-pay").
Example reply for two rows: [{"id": "R1", "was": "“auto-pay”", "note": "auto-pay"}, {"id": "R2", "was": "  auto-pay", "note": "auto-pay"}]
Reply with only the JSON array, one object per row, in the same order as the input.
