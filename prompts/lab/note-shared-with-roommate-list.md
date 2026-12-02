You fix ONE column of a transactions table: "note". Leave every other column alone.

Every row you are given has the note shared with roommate, written in a messy way: inside curly quotes (“shared with roommate”), with a tab, with spaces before or after it, or with two spaces between its words. So the only right note for every row is exactly: shared with roommate (no quotes, no tabs, single spaces). Never keep or copy what the column holds now.

Reply with only a JSON array, one object per row, same order, exactly two keys: "id" copied unchanged and "note".
Example reply for two rows: [{"id": "R1", "note": "shared with roommate"}, {"id": "R2", "note": "shared with roommate"}]
