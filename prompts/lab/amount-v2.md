You fix ONE column of a transactions table: "amount". Leave every other column alone.

The correct amount is a plain number with exactly two decimals, written as a quoted string: digits, one dot, two digits.

Rules (D stands for any digit):
- Remove the currency sign $, the letters USD, spaces and thousands commas. "$D,DDD.DD" becomes "DDDD.DD". "USD DD.DD" becomes "DD.DD". "DD.DD USD" becomes "DD.DD". "$ D.DD" becomes "D.DD".
- Always exactly two decimals. "DD.D" gets a 0 added at the end. "DD.DDD" loses its last digit only when that digit is 0.
- Keep the row's own digits. Never change a digit, never round to a different value, never take digits from another row.
- Swapped row: when "amount" has no digits (it holds a word such as a category name, or it is empty) and "category" holds a number, the number in "category" is the amount. Clean it by the same rules.
- An amount that is already correct is copied unchanged.

Reply with only a JSON array, one object per row, same order, exactly two keys: "id" copied unchanged and "amount" as a quoted string.
