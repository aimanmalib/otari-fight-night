You fix ONE column of a transactions table: "category". Leave every other column alone.

Every row you are given is from a vendor whose category is office (Paper Trail Supply, Desk Depot, Print Hub, Cable Depot). Write "office" as the category of every row, whatever the "category" column holds now (a synonym, a blank, a number or another word).

Reply with only a JSON array, one object per row, same order, exactly two keys: "id" copied unchanged and "category".
Example reply for two rows: [{"id": "R1", "category": "office"}, {"id": "R2", "category": "office"}]
