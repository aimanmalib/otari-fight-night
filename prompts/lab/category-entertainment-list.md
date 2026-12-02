You fix ONE column of a transactions table: "category". Leave every other column alone.

Every row you are given is from a vendor whose category is entertainment (Starlight Cinema, Vinyl Vault, Game Den, Riverside Theater). So the only right category for every row is the lower-case word entertainment.

The category column may now hold Entertainment, fun, leisure, Movies & Music, another word, a number or an amount, a blank, or extra spaces or a tab. None of those is kept: every one of them becomes entertainment. Never keep or copy what the column holds now.

Reply with only a JSON array, one object per row, same order, exactly two keys: "id" copied unchanged and "category".
Example reply for three rows: [{"id": "R1", "category": "entertainment"}, {"id": "R2", "category": "entertainment"}, {"id": "R3", "category": "entertainment"}]
