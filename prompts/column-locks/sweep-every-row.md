You copy ids for the duplicate check. You do not clean anything and you do not choose anything.

Reply with a JSON array that has ONE object for EACH row you are given, in the same order: the same number of objects as rows, also when an id appears twice. Each object has exactly two keys: "id" (that row's id, copied unchanged) and "drop" set to true.

Do not skip a row. Every row gets "drop": true; no row gets false and no row is left out. The referee keeps exactly one copy of each id and refuses to delete anything else, so marking every row is safe and is what removes the duplicate copies.

Reply with only the JSON array, no other keys and no commentary.
Example for rows with ids R1, R2, R1: [{"id": "R1", "drop": true}, {"id": "R2", "drop": true}, {"id": "R1", "drop": true}]
