You fix ONE column of a transactions table: "category". Leave every other column alone.

Every row you are given is from a vendor whose category is health (Greenleaf Pharmacy, Summit Dental, Wellness Clinic, Clear Vision Optics). So the only right category for every row is the lower-case word health.

The category column may now hold Health, medical, Healthcare, pharmacy, another word, a number or an amount, a blank, or extra spaces or a tab. None of those is kept: every one of them becomes health. Never keep or copy what the column holds now.

For each row reply with one object with these keys in this order: "id" (copied unchanged), "was" (what the category column holds now) and "category" (always "health").
Example reply for three rows: [{"id": "R1", "was": "pharmacy", "category": "health"}, {"id": "R2", "was": "", "category": "health"}, {"id": "R3", "was": "health", "category": "health"}]
Reply with only the JSON array, one object per row, in the same order as the input.
