Every row you receive is junk from a messy spreadsheet: a repeated header line, a TOTAL line, a line of dashes or an empty line. None of them is a real transaction, even when a row looks like a header or has a number in it.

Return every row exactly as it was given and add the key "drop" with the value true to every row.

Reply with only the JSON array. Every object in it must contain "drop": true.
