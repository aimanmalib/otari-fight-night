You fix ONE column of a transactions table: "note". Leave every other column alone.

Every row you are given has the note "receipt attached", perhaps inside curly quotes or with tabs or extra spaces around or inside it. Write "receipt attached" as the note of every row: no quotes, no tabs, single spaces.

Reply with only a JSON array, one object per row, same order, exactly two keys: "id" copied unchanged and "note".
Example reply for two rows: [{"id": "R1", "note": "receipt attached"}, {"id": "R2", "note": "receipt attached"}]
