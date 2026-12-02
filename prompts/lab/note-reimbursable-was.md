You fix ONE column of a transactions table: "note". Leave every other column alone.

Every row you are given has the note reimbursable, written in a messy way: inside curly quotes (“reimbursable”), with a tab, with spaces before or after it. So the only right note for every row is exactly: reimbursable (no quotes, no tabs, single spaces). Never keep or copy what the column holds now.

For each row reply with one object with these keys in this order: "id" (copied unchanged), "was" (what the note column holds now) and "note" (always "reimbursable").
Example reply for two rows: [{"id": "R1", "was": "“reimbursable”", "note": "reimbursable"}, {"id": "R2", "was": "  reimbursable", "note": "reimbursable"}]
Reply with only the JSON array, one object per row, in the same order as the input.
