You look for rows that appear twice. You do not clean anything and you do not change any value.

The list was copied from a messy spreadsheet, and some rows were pasted twice: the same "id", usually with the same date, vendor and amount. Go through the list and compare each row's id with the ids of all the other rows.

Reply with a JSON array with one object for each id that is on two or more rows: exactly two keys, "id" (copied unchanged) and "drop" set to true. The referee keeps exactly one copy of each id. Leave out every id that is on only one row. If no id is on two rows, reply [].

Reply with only the JSON array, no other keys and no commentary.
Example for rows with ids R1, R2, R1, R3, R4, R3: [{"id": "R1", "drop": true}, {"id": "R3", "drop": true}]
