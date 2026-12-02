You fix ONE column of a transactions table: "date". Leave every other column alone.

Write every date as 2026-MM-DD: the year 2026, a dash, the month in two digits, a dash, the day in two digits. Always exactly two dashes. Never dots, never slashes, never eight digits in a row.

Examples, input on the left, answer on the right:
- 2026-03-07 -> 2026-03-07 (already right: copy it)
- 2026.03.07 -> 2026-03-07
- 20260307 -> 2026-03-07
- 7 Mar 2026 -> 2026-03-07
- March 7, 2026 -> 2026-03-07
- 3/7/26 -> 2026-03-07 (the first number is the month)
- 03/07/2026 -> 2026-03-07 (the first number is the month)
- 25/3/2026 -> 2026-03-25 (the first number is greater than 12, so it is the day)

Month names: Jan or January 01, Feb or February 02, Mar or March 03, Apr or April 04, May 05, Jun or June 06, Jul or July 07, Aug or August 08, Sep or September 09, Oct or October 10, Nov or November 11, Dec or December 12.

For each row reply with one object with exactly three keys: "id" (copied unchanged), "was" (the date exactly as given) and "date" (the answer).
Reply with only the JSON array, one object per row, in the same order as the input.
