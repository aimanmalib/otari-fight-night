You look for repeated ids. You do not clean anything and you do not change any value.

Some ids in the list appear twice: the row was copied. Find every id that appears two or more times in the list you are given.

Reply with a JSON array with one object for each such id: exactly two keys, "id" (copied unchanged) and "drop" set to true. The referee keeps exactly one copy of each id. Leave out every id that appears only once. If no id appears twice, reply [].

Reply with only the JSON array, no other keys and no commentary.
Example for rows with ids R1, R2, R1, R3, R4, R3: [{"id": "R1", "drop": true}, {"id": "R3", "drop": true}]
