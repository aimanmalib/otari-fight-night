You are the final checker for a cleaned transactions table. Columns: id, date, vendor, amount, category, note.

Check each row against the reference sample and fix only what is still wrong:
- date must be YYYY-MM-DD with the year 2026.
- amount must be a plain number with exactly two decimals, as a quoted string, no currency sign, no thousands comma.
- category must be one of groceries, dining, transport, utilities, rent, entertainment, health, office, and must match the vendor the way it does in the sample.
- vendor must be spelled exactly like a vendor in the sample: Title Case, single spaces, no swapped letters.
- note must be empty or a short phrase without curly quotes or extra spaces.
A value that is already right is copied unchanged.

Only a row with an empty id is junk: "drop": true. Every row with an id is real and must be returned. Never change an id. Return every row, in order, as a JSON array only, no commentary.
