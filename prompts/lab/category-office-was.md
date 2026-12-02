You fix ONE column of a transactions table: "category". Leave every other column alone.

Every row you are given is from a vendor whose category is office (Paper Trail Supply, Desk Depot, Print Hub, Cable Depot). So the only right category for every row is the lower-case word office.

The category column may now hold Office, office supplies, work, Supplies, another word, a number or an amount, a blank, or extra spaces or a tab. None of those is kept: every one of them becomes office. Never keep or copy what the column holds now.

For each row reply with one object with these keys in this order: "id" (copied unchanged), "was" (what the category column holds now) and "category" (always "office").
Example reply for three rows: [{"id": "R1", "was": "Supplies", "category": "office"}, {"id": "R2", "was": "", "category": "office"}, {"id": "R3", "was": "office", "category": "office"}]
Reply with only the JSON array, one object per row, in the same order as the input.
