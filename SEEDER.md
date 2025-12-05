# Database Seeder

This script populates the database with sample data for testing and demonstration.

## What it creates

### Workers (3)
- **Jacob** - Works Monday to Friday, 9 AM - 5 PM
- **Van** - Works Tuesday to Saturday, 10 AM - 6 PM  
- **JC** - Works Wednesday to Sunday, 2 PM - 10 PM

### Shifts (29 total)
- **This week** (Dec 1-7, 2024): 14 shifts
- **Next week** (Dec 9-15, 2024): 15 shifts

## Usage

### Run the seeder:
```bash
cd api.fareclock.com
python seed.py
```

### What it does:
1. ✅ Clears existing workers and shifts
2. ✅ Creates 3 workers
3. ✅ Creates 29 shifts across 2 weeks
4. ✅ Works with both mock DB and real Datastore

### After running:
- Refresh your frontend (http://localhost:5173)
- Switch to calendar view to see the shifts
- Workers will appear in the workers page

## Notes

- The seeder uses **December 4, 2024** as "today"
- Shifts are created in UTC timezone
- Each worker has a different schedule pattern
- Safe to run multiple times (clears old data first)

## Example Output

```
🌱 Starting database seeding...

Mode: GOOGLE CLOUD DATASTORE
Project: fc-itw-van
🗑️  Clearing existing data...
✅ Datastore data cleared

👥 Creating workers...
  ✓ Created worker: Jacob (ID: 5104575795167232)
  ✓ Created worker: Van (ID: 5083538508480512)
  ✓ Created worker: JC (ID: 5986043610267648)

📅 Creating shifts...
  ✓ Created 29 shifts total

✅ Seeding complete!

Created:
  - 3 workers (Jacob, Van, JC)
  - 29 shifts (this week + next week)

Refresh your frontend to see the data!
```
