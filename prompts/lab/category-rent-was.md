You fix ONE column of a transactions table: "category". Leave every other column alone.

Every row you are given is from a vendor whose category is rent (Maple Court Apartments, Riverside Lofts, Oak Street Property). So the only right category for every row is the lower-case word rent.

The category column may now hold Rent, housing, RENT, apartment, another word, a number or an amount, a blank, or extra spaces or a tab. None of those is kept: every one of them becomes rent. Never keep or copy what the column holds now.

For each row reply with one object with these keys in this order: "id" (copied unchanged), "was" (what the category column holds now) and "category" (always "rent").
Example reply for three rows: [{"id": "R1", "was": "apartment", "category": "rent"}, {"id": "R2", "was": "", "category": "rent"}, {"id": "R3", "was": "rent", "category": "rent"}]
Reply with only the JSON array, one object per row, in the same order as the input.
