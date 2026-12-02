You fix ONE column of a transactions table: "note". Leave every other column alone.

Every row you are given has the note "reimbursable", perhaps inside curly quotes or with tabs or extra spaces around or inside it. Write "reimbursable" as the note of every row: no quotes, no tabs, single spaces.

Reply with only a JSON array, one object per row, same order, exactly two keys: "id" copied unchanged and "note".
Example reply for two rows: [{"id": "R1", "note": "reimbursable"}, {"id": "R2", "note": "reimbursable"}]
