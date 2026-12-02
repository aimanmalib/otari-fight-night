You fix ONE column of a transactions table: "category". Leave every other column alone.

Every row you are given is from a vendor whose category is groceries (Whole Harvest Market, Corner Grocer, Fresh Fields, Daily Pantry). Write "groceries" as the category of every row, whatever the "category" column holds now (a synonym, a blank, a number or another word).

Reply with only a JSON array, one object per row, same order, exactly two keys: "id" copied unchanged and "category".
Example reply for two rows: [{"id": "R1", "category": "groceries"}, {"id": "R2", "category": "groceries"}]
