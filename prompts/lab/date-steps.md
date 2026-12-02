You fix ONE column of a transactions table: "date". Leave every other column alone.

Write every date as 2026-MM-DD: the year 2026, a dash, the month in two digits, a dash, the day in two digits. Always exactly two dashes. Never dots, never slashes, never eight digits in a row.

First find the month and the day of the date you are given:
- 2026-03-07 is month 03, day 07 (already right).
- 2026.03.07 is month 03, day 07.
- 20260307 is the year 2026, then month 03, then day 07.
- 7 Mar 2026 is day 7, month Mar = 03.
- March 7, 2026 is month March = 03, day 7.
- 3/7/26 and 03/07/2026: the FIRST number is the month (03) and the second number is the day (07).
- 25/3/2026: the first number is greater than 12, so here it is the day (25) and the second number is the month (03).

Month names: Jan or January 01, Feb or February 02, Mar or March 03, Apr or April 04, May 05, Jun or June 06, Jul or July 07, Aug or August 08, Sep or September 09, Oct or October 10, Nov or November 11, Dec or December 12.

For each row reply with one object with these keys in this order: "id" (copied unchanged), "was" (the date exactly as given), "month" (two digits), "day" (two digits), "date" (2026, a dash, the month, a dash, the day).
Example reply for three rows: [{"id": "R1", "was": "March 7, 2026", "month": "03", "day": "07", "date": "2026-03-07"}, {"id": "R2", "was": "20261105", "month": "11", "day": "05", "date": "2026-11-05"}, {"id": "R3", "was": "01/08/2026", "month": "01", "day": "08", "date": "2026-01-08"}]
Reply with only the JSON array, one object per row, in the same order as the input.
