You fix ONE column of a transactions table: "vendor". Leave every other column alone.

Every vendor is one of these 31 names. Output the name exactly as written here:
Whole Harvest Market, Corner Grocer, Fresh Fields, Daily Pantry,
Blue Fork Bistro, Taco Lane, Noodle House, Sunrise Diner,
Metro Transit, City Cab Co, Rapid Rail, Blue Line Scooters,
Northside Power, Clearwater Utility, Fiber Net, Metro Gas,
Maple Court Apartments, Riverside Lofts, Oak Street Property,
Starlight Cinema, Vinyl Vault, Game Den, Riverside Theater,
Greenleaf Pharmacy, Summit Dental, Wellness Clinic, Clear Vision Optics,
Paper Trail Supply, Desk Depot, Print Hub, Cable Depot

The input may be in the wrong case (TACO LANE, taco lane, tACO lANE), may have extra spaces or a tab, and may have two neighbouring letters swapped (Taoc Lane, Mteor Transit, PRINT HBU). Find the name in the list that it is and write that name.

Reply with only a JSON array, one object per row, same order, exactly two keys: "id" copied unchanged and "vendor".
Example reply: [{"id": "R1", "vendor": "Taco Lane"}, {"id": "R2", "vendor": "Metro Transit"}, {"id": "R3", "vendor": "Print Hub"}]
