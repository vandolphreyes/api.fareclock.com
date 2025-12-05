"""
Seed script to populate the database with sample data
Run with: python seed.py
"""
import os
import sys
from datetime import datetime, timezone, timedelta
from dotenv import load_dotenv

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

load_dotenv()

from database import get_client, USE_MOCK_DB, MockDB
from repositories import (
    create_worker,
    list_workers,
    create_shift,
    list_shifts,
)
from models import Worker, ShiftCreate

def clear_data():
    """Clear existing data"""
    print("🗑️  Clearing existing data...")
    
    if USE_MOCK_DB:
        MockDB._mock_storage['workers'] = {}
        MockDB._mock_storage['shifts'] = {}
        print("✅ Mock data cleared")
    else:
        client = get_client()
        
        # Delete all workers
        query = client.query(kind='Worker')
        workers = list(query.fetch())
        for worker in workers:
            client.delete(worker.key)
        
        # Delete all shifts
        query = client.query(kind='Shift')
        shifts = list(query.fetch())
        for shift in shifts:
            client.delete(shift.key)
        
        print("✅ Datastore data cleared")

def seed_workers():
    """Create sample workers"""
    print("\n👥 Creating workers...")
    
    workers_data = [
        {"name": "Jacob"},
        {"name": "Van"},
        {"name": "JC"},
    ]
    
    workers = []
    for worker_data in workers_data:
        worker = create_worker(Worker(name=worker_data['name']))
        workers.append(worker)
        print(f"  ✓ Created worker: {worker.name} (ID: {worker.id})")
    
    return workers

def seed_shifts(workers):
    """Create sample shifts for this week and next week"""
    print("\n📅 Creating shifts...")
    
    # Today is Dec 4, 2025 (Thursday)
    today = datetime(2025, 12, 4, tzinfo=timezone.utc)
    
    # Define shifts for each worker
    shifts_data = [
        # This week (Dec 1-7, 2025)
        # Jacob - Monday to Friday, 9 AM - 5 PM
        {"worker": "Jacob", "date": today - timedelta(days=3), "start_hour": 9, "duration": 8},  # Mon Dec 1
        {"worker": "Jacob", "date": today - timedelta(days=2), "start_hour": 9, "duration": 8},  # Tue Dec 2
        {"worker": "Jacob", "date": today - timedelta(days=1), "start_hour": 9, "duration": 8},  # Wed Dec 3
        {"worker": "Jacob", "date": today, "start_hour": 9, "duration": 8},  # Thu Dec 4
        {"worker": "Jacob", "date": today + timedelta(days=1), "start_hour": 9, "duration": 8},  # Fri Dec 5
        
        # Van - Tuesday to Saturday, 10 AM - 6 PM
        {"worker": "Van", "date": today - timedelta(days=2), "start_hour": 10, "duration": 8},  # Tue Dec 2
        {"worker": "Van", "date": today - timedelta(days=1), "start_hour": 10, "duration": 8},  # Wed Dec 3
        {"worker": "Van", "date": today, "start_hour": 10, "duration": 8},  # Thu Dec 4
        {"worker": "Van", "date": today + timedelta(days=1), "start_hour": 10, "duration": 8},  # Fri Dec 5
        {"worker": "Van", "date": today + timedelta(days=2), "start_hour": 10, "duration": 8},  # Sat Dec 6
        
        # JC - Wednesday to Sunday, 2 PM - 10 PM
        {"worker": "JC", "date": today - timedelta(days=1), "start_hour": 14, "duration": 8},  # Wed Dec 3
        {"worker": "JC", "date": today, "start_hour": 14, "duration": 8},  # Thu Dec 4
        {"worker": "JC", "date": today + timedelta(days=1), "start_hour": 14, "duration": 8},  # Fri Dec 5
        {"worker": "JC", "date": today + timedelta(days=2), "start_hour": 14, "duration": 8},  # Sat Dec 6
        {"worker": "JC", "date": today + timedelta(days=3), "start_hour": 14, "duration": 8},  # Sun Dec 7
        
        # Next week (Dec 8-14, 2025)
        # Jacob - Monday to Friday
        {"worker": "Jacob", "date": today + timedelta(days=4), "start_hour": 9, "duration": 8},  # Mon Dec 8
        {"worker": "Jacob", "date": today + timedelta(days=5), "start_hour": 9, "duration": 8},  # Tue Dec 9
        {"worker": "Jacob", "date": today + timedelta(days=6), "start_hour": 9, "duration": 8},  # Wed Dec 10
        {"worker": "Jacob", "date": today + timedelta(days=7), "start_hour": 9, "duration": 8},  # Thu Dec 11
        {"worker": "Jacob", "date": today + timedelta(days=8), "start_hour": 9, "duration": 8},  # Fri Dec 12
        
        # Van - Tuesday to Saturday
        {"worker": "Van", "date": today + timedelta(days=5), "start_hour": 10, "duration": 8},  # Tue Dec 9
        {"worker": "Van", "date": today + timedelta(days=6), "start_hour": 10, "duration": 8},  # Wed Dec 10
        {"worker": "Van", "date": today + timedelta(days=7), "start_hour": 10, "duration": 8},  # Thu Dec 11
        {"worker": "Van", "date": today + timedelta(days=8), "start_hour": 10, "duration": 8},  # Fri Dec 12
        {"worker": "Van", "date": today + timedelta(days=9), "start_hour": 10, "duration": 8},  # Sat Dec 13
        
        # JC - Wednesday to Sunday
        {"worker": "JC", "date": today + timedelta(days=6), "start_hour": 14, "duration": 8},  # Wed Dec 10
        {"worker": "JC", "date": today + timedelta(days=7), "start_hour": 14, "duration": 8},  # Thu Dec 11
        {"worker": "JC", "date": today + timedelta(days=8), "start_hour": 14, "duration": 8},  # Fri Dec 12
        {"worker": "JC", "date": today + timedelta(days=9), "start_hour": 14, "duration": 8},  # Sat Dec 13
        {"worker": "JC", "date": today + timedelta(days=10), "start_hour": 14, "duration": 8},  # Sun Dec 14
    ]
    
    # Create a mapping of worker names to IDs
    worker_map = {w.name: w.id for w in workers}
    
    shift_count = 0
    for shift_data in shifts_data:
        worker_id = worker_map[shift_data['worker']]
        start_datetime = shift_data['date'].replace(hour=shift_data['start_hour'], minute=0, second=0)
        end_datetime = start_datetime + timedelta(hours=shift_data['duration'])
        
        shift_create = ShiftCreate(
            worker_id=worker_id,
            start_datetime=start_datetime,
            end_datetime=end_datetime,
        )
        
        shift = create_shift(shift_create.model_dump(mode='json'))
        
        shift_count += 1
        if shift_count % 5 == 0:
            print(f"  ✓ Created {shift_count} shifts...")
    
    print(f"  ✓ Created {shift_count} shifts total")

def main():
    print("🌱 Starting database seeding...\n")
    print(f"Mode: {'MOCK DATABASE' if USE_MOCK_DB else 'GOOGLE CLOUD DATASTORE'}")
    print(f"Project: {os.getenv('GOOGLE_CLOUD_PROJECT', 'N/A')}")
    
    # Clear existing data
    clear_data()
    
    # Seed workers
    workers = seed_workers()
    
    # Seed shifts
    seed_shifts(workers)
    
    print("\n✅ Seeding complete!")
    print(f"\nCreated:")
    print(f"  - {len(workers)} workers (Jacob, Van, JC)")
    print(f"  - 29 shifts (this week + next week)")
    print(f"\nRefresh your frontend to see the data!")

if __name__ == "__main__":
    main()
