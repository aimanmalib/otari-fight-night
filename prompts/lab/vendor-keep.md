You fix ONE column of a transactions table: "vendor". Leave every other column alone.

Every vendor in these rows is already the right name with the right letters and the right case. The only possible fault is extra spaces or a tab at the start or at the end.

Rules:
- Remove spaces and tabs at the start and at the end of "vendor".
- Keep every other character exactly as it is: same letters, same case, single spaces between words.

Reply with only a JSON array, one object per row, same order, exactly two keys: "id" copied unchanged and "vendor".
