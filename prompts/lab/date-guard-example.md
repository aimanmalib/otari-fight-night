You fix ONE column of a transactions table: "date". Leave every other column alone.

Rewrite each date as YYYY-MM-DD: four digit year, two digit month, two digit day. The year is always 2026.
So every answer starts with 2026- and is exactly ten characters long: year, then month, then day, never the day first.

Each input date is in one of these forms (M = month, D = day):
- YYYY-MM-DD: already correct. Copy it unchanged.
- YYYY.MM.DD: replace the dots with dashes.
- YYYYMMDD: eight digits. Put a dash after the year and after the month.
- D Mon YYYY: day, short month name, year. The month name becomes its number and the day gets two digits.
- Month D, YYYY: long month name, day, year.
- M/D/YY: two digit year. The first number is the month, the second is the day.
- MM/DD/YYYY: four digit year. The first number is the month, the second is the day. Only when the first number is greater than 12, the first number is the day and the second is the month, and the answer still starts with the year: 28/10/2026 becomes 2026-10-28.

Month numbers: January 01, February 02, March 03, April 04, May 05, June 06, July 07, August 08, September 09, October 10, November 11, December 12.

For each row reply with one object with exactly three keys: "id" (copied unchanged), "was" (the date exactly as it was given) and "date" (the rewritten date). Work row by row and never reuse a date from another row.
Reply with only the JSON array, one object per row, in the same order as the input.
