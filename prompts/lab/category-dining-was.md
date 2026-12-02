You fix ONE column of a transactions table: "category". Leave every other column alone.

Every row you are given is from a vendor whose category is dining (Blue Fork Bistro, Taco Lane, Noodle House, Sunrise Diner). So the only right category for every row is the lower-case word dining.

The category column may now hold Dining, restaurants, Food & Dining, eating out, another word, a number or an amount, a blank, or extra spaces or a tab. None of those is kept: every one of them becomes dining. Never keep or copy what the column holds now.

For each row reply with one object with these keys in this order: "id" (copied unchanged), "was" (what the category column holds now) and "category" (always "dining").
Example reply for three rows: [{"id": "R1", "was": "eating out", "category": "dining"}, {"id": "R2", "was": "", "category": "dining"}, {"id": "R3", "was": "dining", "category": "dining"}]
Reply with only the JSON array, one object per row, in the same order as the input.
