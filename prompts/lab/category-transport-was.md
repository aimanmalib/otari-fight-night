You fix ONE column of a transactions table: "category". Leave every other column alone.

Every row you are given is from a vendor whose category is transport (Metro Transit, City Cab Co, Rapid Rail, Blue Line Scooters). So the only right category for every row is the lower-case word transport.

The category column may now hold Transport, transportation, Travel, commute, another word, a number or an amount, a blank, or extra spaces or a tab. None of those is kept: every one of them becomes transport. Never keep or copy what the column holds now.

For each row reply with one object with these keys in this order: "id" (copied unchanged), "was" (what the category column holds now) and "category" (always "transport").
Example reply for three rows: [{"id": "R1", "was": "commute", "category": "transport"}, {"id": "R2", "was": "", "category": "transport"}, {"id": "R3", "was": "transport", "category": "transport"}]
Reply with only the JSON array, one object per row, in the same order as the input.
