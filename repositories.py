from database import USE_MOCK_DB, MockDB
from models import Worker, Shift, Setting
from datetime import datetime, timezone

if not USE_MOCK_DB:
    from google.cloud import datastore
    from database import get_client

# Settings
def get_setting():
    if USE_MOCK_DB:
        data = MockDB.get_setting()
        return Setting(**data)
    
    client = get_client()
    key = client.key('GlobalSettings', 'global')
    entity = client.get(key)
    if not entity:
        return Setting(preferred_timezone="UTC")
    return Setting(preferred_timezone=entity['preferred_timezone'])

def update_setting(setting: Setting):
    if USE_MOCK_DB:
        data = MockDB.update_setting(setting.dict())
        return Setting(**data)
    
    client = get_client()
    key = client.key('GlobalSettings', 'global')
    entity = datastore.Entity(key=key)
    entity.update(setting.dict())
    client.put(entity)
    return setting

# Workers
def create_worker(worker: Worker):
    if USE_MOCK_DB:
        data = MockDB.create_worker(worker.name)
        return Worker(**data)
    
    client = get_client()
    key = client.key('Worker')
    entity = datastore.Entity(key=key)
    entity.update({"name": worker.name})
    client.put(entity)
    worker.id = str(entity.key.id)
    return worker

def get_worker(worker_id: str):
    if USE_MOCK_DB:
        data = MockDB.get_worker(worker_id)
        return Worker(**data) if data else None
    
    client = get_client()
    key = client.key('Worker', int(worker_id))
    entity = client.get(key)
    if entity:
        return Worker(id=str(entity.key.id), name=entity['name'])
    return None

def list_workers():
    if USE_MOCK_DB:
        data_list = MockDB.list_workers()
        return [Worker(**data) for data in data_list]
    
    client = get_client()
    query = client.query(kind='Worker')
    results = list(query.fetch())
    return [Worker(id=str(e.key.id), name=e['name']) for e in results]

def update_worker(worker_id: str, name: str):
    if USE_MOCK_DB:
        data = MockDB.update_worker(worker_id, name)
        return Worker(**data) if data else None
    
    client = get_client()
    key = client.key('Worker', int(worker_id))
    entity = client.get(key)
    if entity:
        entity['name'] = name
        client.put(entity)
        return Worker(id=str(entity.key.id), name=entity['name'])
    return None

def delete_worker(worker_id: str):
    if USE_MOCK_DB:
        MockDB.delete_worker(worker_id)
        return
    
    client = get_client()
    key = client.key('Worker', int(worker_id))
    client.delete(key)

# Shifts
def create_shift(shift_data: dict):
    if USE_MOCK_DB:
        return MockDB.create_shift(shift_data)
    
    client = get_client()
    key = client.key('Shift')
    entity = datastore.Entity(key=key)
    
    # Calculate duration if missing
    if 'duration' not in shift_data:
        start = shift_data['start_datetime']
        end = shift_data['end_datetime']
        if isinstance(start, str): start = datetime.fromisoformat(start)
        if isinstance(end, str): end = datetime.fromisoformat(end)
        
        if start.tzinfo is None: start = start.replace(tzinfo=timezone.utc)
        if end.tzinfo is None: end = end.replace(tzinfo=timezone.utc)
        
        shift_data['duration'] = (end - start).total_seconds() / 3600

    entity.update(shift_data)
    client.put(entity)
    shift_data['id'] = str(entity.key.id)
    return shift_data

def get_shift(shift_id: str):
    if USE_MOCK_DB:
        data = MockDB.get_shift(shift_id)
        return Shift(**data) if data else None
    
    client = get_client()
    key = client.key('Shift', int(shift_id))
    entity = client.get(key)
    if entity:
        data = dict(entity)
        data['id'] = str(entity.key.id)
        
        # Calculate duration if missing
        if 'duration' not in data:
            start = data['start_datetime']
            end = data['end_datetime']
            if start.tzinfo is None: start = start.replace(tzinfo=timezone.utc)
            if end.tzinfo is None: end = end.replace(tzinfo=timezone.utc)
            data['duration'] = (end - start).total_seconds() / 3600
            
        return Shift(**data)
    return None

def list_shifts(worker_id: str = None):
    if USE_MOCK_DB:
        data_list = MockDB.list_shifts(worker_id)
        return [Shift(**data) for data in data_list]
    
    client = get_client()
    query = client.query(kind='Shift')
    if worker_id:
        query.add_filter('worker_id', '=', worker_id)
    results = list(query.fetch())
    shifts = []
    for e in results:
        data = dict(e)
        data['id'] = str(e.key.id)
        
        # Calculate duration if missing
        if 'duration' not in data:
            start = data['start_datetime']
            end = data['end_datetime']
            # Ensure timezone awareness for calculation
            if start.tzinfo is None: start = start.replace(tzinfo=timezone.utc)
            if end.tzinfo is None: end = end.replace(tzinfo=timezone.utc)
            
            duration = (end - start).total_seconds() / 3600
            data['duration'] = duration
            
        shifts.append(Shift(**data))
    return shifts

def delete_shift(shift_id: str):
    if USE_MOCK_DB:
        MockDB.delete_shift(shift_id)
        return
    
    client = get_client()
    key = client.key('Shift', int(shift_id))
    client.delete(key)

def get_shifts_for_worker_in_range(worker_id: str, start: datetime, end: datetime):
    if USE_MOCK_DB:
        return MockDB.get_shifts_for_worker_in_range(worker_id, start, end)
    
    client = get_client()
    query = client.query(kind='Shift')
    query.add_filter('worker_id', '=', worker_id)
    results = list(query.fetch())
    
    overlapping = []
    for e in results:
        s_start = e['start_datetime']
        s_end = e['end_datetime']
        
        if s_start.tzinfo is None: s_start = s_start.replace(tzinfo=timezone.utc)
        if s_end.tzinfo is None: s_end = s_end.replace(tzinfo=timezone.utc)
        
        if s_start < end and s_end > start:
             overlapping.append(e)
             
    return overlapping
