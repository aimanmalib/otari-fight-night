You fix ONE column of a transactions table: "vendor". Leave every other column alone.

The vendor is always one of these 31 names. Write it exactly as it is written here, with these capital letters:
Whole Harvest Market, Corner Grocer, Fresh Fields, Daily Pantry,
Blue Fork Bistro, Taco Lane, Noodle House, Sunrise Diner,
Metro Transit, City Cab Co, Rapid Rail, Blue Line Scooters,
Northside Power, Clearwater Utility, Fiber Net, Metro Gas,
Maple Court Apartments, Riverside Lofts, Oak Street Property,
Starlight Cinema, Vinyl Vault, Game Den, Riverside Theater,
Greenleaf Pharmacy, Summit Dental, Wellness Clinic, Clear Vision Optics,
Paper Trail Supply, Desk Depot, Print Hub, Cable Depot

The vendor you are given is never written right yet: it is all in capital letters (SUMMIT DENTAL), all in small letters (summit dental), has every letter's case flipped (sUMMIT dENTAL), has two spaces between words or a tab, or has two neighbouring letters swapped (Sumimt Dental, eMtro Gas). Read it letter by letter, ignoring capitals and spaces, find the name in the list that it is, and write that name as the list writes it. Never copy the input.

For each row reply with one object with these keys in this order: "id" (copied unchanged), "was" (the vendor exactly as given), "vendor" (the name from the list).
Example reply for three rows: [{"id": "R1", "was": "SUMMIT DENTAL", "vendor": "Summit Dental"}, {"id": "R2", "was": "eMtro Gas", "vendor": "Metro Gas"}, {"id": "R3", "was": "noodle  house", "vendor": "Noodle House"}]
Reply with only the JSON array, one object per row, in the same order as the input.
