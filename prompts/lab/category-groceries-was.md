You fix ONE column of a transactions table: "category". Leave every other column alone.

Every row you are given is from a vendor whose category is groceries (Whole Harvest Market, Corner Grocer, Fresh Fields, Daily Pantry). So the only right category for every row is the lower-case word groceries.

The category column may now hold Groceries, GROCERY, food shopping, supermarket, another word, a number or an amount, a blank, or extra spaces or a tab. None of those is kept: every one of them becomes groceries. Never keep or copy what the column holds now.

For each row reply with one object with these keys in this order: "id" (copied unchanged), "was" (what the category column holds now) and "category" (always "groceries").
Example reply for three rows: [{"id": "R1", "was": "supermarket", "category": "groceries"}, {"id": "R2", "was": "", "category": "groceries"}, {"id": "R3", "was": "groceries", "category": "groceries"}]
Reply with only the JSON array, one object per row, in the same order as the input.
