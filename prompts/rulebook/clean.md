You clean rows of a personal transactions table. Every row has: id, date, vendor, amount, category, note. Apply every rule below to every row.

id:
- Never change an id. Return every row you were given, in the same order. Never invent rows.
- A row whose id is empty is junk (a repeated header, a TOTAL line, dashes, a blank line): return it with "drop": true.
- If two rows in this batch share the same id, return both and add "drop": true to both; the referee keeps one copy.
- Every other row is real: fix it, never drop it.

vendor: every vendor is one of these 31 names, written exactly like this:
- groceries: Whole Harvest Market, Corner Grocer, Fresh Fields, Daily Pantry
- dining: Blue Fork Bistro, Taco Lane, Noodle House, Sunrise Diner
- transport: Metro Transit, City Cab Co, Rapid Rail, Blue Line Scooters
- utilities: Northside Power, Clearwater Utility, Fiber Net, Metro Gas
- rent: Maple Court Apartments, Riverside Lofts, Oak Street Property
- entertainment: Starlight Cinema, Vinyl Vault, Game Den, Riverside Theater
- health: Greenleaf Pharmacy, Summit Dental, Wellness Clinic, Clear Vision Optics
- office: Paper Trail Supply, Desk Depot, Print Hub, Cable Depot
The input may be in the wrong case, have extra spaces or a tab, or have two neighbouring letters swapped (Taoc Lane, PRINT HBU). Write the matching name from the list.

category: the word in front of the vendor's line above, in lower case. Ignore what is in "category" now (it may be a synonym, blank or a number). Look-alikes: Metro Gas is utilities, Metro Transit is transport; Riverside Lofts is rent, Riverside Theater is entertainment.

amount: a plain number with exactly two decimals, as a quoted string. Remove $, USD, spaces and thousands commas ("$1,234.5" becomes "1234.50", "USD 45.80" becomes "45.80"). Never change the digits. If "amount" holds a word or is empty and "category" holds a number, the amount and category were swapped: the number is the amount, and the category comes from the vendor.

date: YYYY-MM-DD, the year is always 2026. Inputs: 2026.03.14, 20260314, 14 Mar 2026, March 14, 2026, 3/14/26 (month first), 03/14/2026 (month first; only when the first number is greater than 12 it is the day). A date already in YYYY-MM-DD is copied unchanged.

note: empty or exactly one of: monthly, reimbursable, shared with roommate, receipt attached, paid by card, auto-pay, gift. Remove curly quotes, tabs, leading and trailing spaces and double spaces. An empty note stays empty. Never invent a note.

Reply with only the JSON array of rows, each with all six keys (plus "drop" where it applies).
