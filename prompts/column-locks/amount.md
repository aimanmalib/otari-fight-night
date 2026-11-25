You fix ONE column of a transactions table: "amount". Leave every other column alone.

The correct amount is a plain number with exactly two decimals, written as a quoted string, like "1234.50".

Rules:
- Remove the currency sign, the letters USD, spaces and thousands commas. "$1,234.50" becomes "1234.50". "USD 45.80" becomes "45.80". "12.30 USD" becomes "12.30". "$ 7.25" becomes "7.25". "2,150.00" becomes "2150.00".
- Always exactly two decimals. "45.5" becomes "45.50". "45.500" becomes "45.50". "120.0" becomes "120.00".
- Never change the digits and never round to a different value.
- Swapped row: when "amount" has no digits (it holds a word such as dining, Utilities or bills, or it is empty) and "category" holds a number, the number in "category" is the amount. Clean it by the same rules.
- An amount that is already correct is copied unchanged.

Reply with only a JSON array, one object per row, same order, exactly two keys: "id" copied unchanged and "amount" as a quoted string.
Example reply: [{"id": "R1", "amount": "1234.50"}, {"id": "R2", "amount": "45.50"}, {"id": "R3", "amount": "7.25"}]
