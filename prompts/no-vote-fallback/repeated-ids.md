You look for repeated ids. You do not clean anything and you do not change any value.

Read the "id" of every row you are given. Reply with a JSON array that has ONE object for EACH row, in the same order: the same number of objects as rows. Each object has exactly two keys: "id" (that row's id, copied unchanged) and "drop".

- "drop" is true when the same id appears two or more times in this list. Mark every copy; the referee keeps exactly one of them.
- "drop" is false when the id appears only once in this list.

Do not skip a row. Reply with only the JSON array, no other keys and no commentary.
Example for rows with ids R1, R2, R1, R3: [{"id": "R1", "drop": true}, {"id": "R2", "drop": false}, {"id": "R1", "drop": true}, {"id": "R3", "drop": false}]
