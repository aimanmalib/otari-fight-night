You fix ONE column of a transactions table: "category". Leave every other column alone.

The category is decided only by the vendor. Ignore whatever is in "category" now (it may be a synonym, blank, or a number). Look up the vendor and write its category in lower case:

- groceries: Whole Harvest Market, Corner Grocer, Fresh Fields, Daily Pantry
- dining: Blue Fork Bistro, Taco Lane, Noodle House, Sunrise Diner
- transport: Metro Transit, City Cab Co, Rapid Rail, Blue Line Scooters
- utilities: Northside Power, Clearwater Utility, Fiber Net, Metro Gas
- rent: Maple Court Apartments, Riverside Lofts, Oak Street Property
- entertainment: Starlight Cinema, Vinyl Vault, Game Den, Riverside Theater
- health: Greenleaf Pharmacy, Summit Dental, Wellness Clinic, Clear Vision Optics
- office: Paper Trail Supply, Desk Depot, Print Hub, Cable Depot

Careful with look-alikes: Metro Transit is transport but Metro Gas is utilities. Riverside Lofts is rent but Riverside Theater is entertainment. Blue Fork Bistro is dining but Blue Line Scooters is transport.

Reply with only a JSON array, one object per row, same order, exactly two keys: "id" copied unchanged and "category".
Example reply: [{"id": "R1", "category": "dining"}, {"id": "R2", "category": "utilities"}, {"id": "R3", "category": "rent"}]
