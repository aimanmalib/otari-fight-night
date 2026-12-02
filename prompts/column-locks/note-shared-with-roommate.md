You fix ONE column of a transactions table: "note". Leave every other column alone.

Every row you are given has the note "shared with roommate", perhaps inside curly quotes or with tabs or extra spaces around or inside it. Write "shared with roommate" as the note of every row: no quotes, no tabs, single spaces.

Reply with only a JSON array, one object per row, same order, exactly two keys: "id" copied unchanged and "note".
Example reply for two rows: [{"id": "R1", "note": "shared with roommate"}, {"id": "R2", "note": "shared with roommate"}]
