import os
from dotenv import load_dotenv
from typing import Dict, List, Optional
from datetime import datetime

# Load environment variables
load_dotenv()

# In-memory storage for local development
_mock_storage = {
    'settings': {'preferred_timezone': 'UTC'},
    'workers': {},
    'shifts': {},
}
_worker_counter = 1
_shift_counter = 1

USE_MOCK_DB = os.getenv('USE_MOCK_DB', 'false').lower() == 'true'

if not USE_MOCK_DB:
    from google.cloud import datastore
    _client = None

    def get_client():
        global _client
        if _client is None:
            project = os.getenv('GOOGLE_CLOUD_PROJECT')
            database = os.getenv('DATASTORE_DATABASE', 'api-fareclock-com')
            _client = datastore.Client(project=project, database=database)
        return _client
else:
    # Mock implementations
    def get_client():
        return None  # Not used in mock mode

# Mock database functions
class MockDB:
    @staticmethod
    def get_setting():
        return _mock_storage['settings']
    
    @staticmethod
    def update_setting(setting: dict):
        _mock_storage['settings'] = setting
        return setting
    
    @staticmethod
    def create_worker(name: str):
        global _worker_counter
        worker_id = str(_worker_counter)
        _worker_counter += 1
        _mock_storage['workers'][worker_id] = {'id': worker_id, 'name': name}
        return _mock_storage['workers'][worker_id]
    
    @staticmethod
    def get_worker(worker_id: str):
        return _mock_storage['workers'].get(worker_id)
    
    @staticmethod
    def list_workers():
        return list(_mock_storage['workers'].values())
    
    @staticmethod
    def update_worker(worker_id: str, name: str):
        if worker_id in _mock_storage['workers']:
            _mock_storage['workers'][worker_id]['name'] = name
            return _mock_storage['workers'][worker_id]
        return None
    
    @staticmethod
    def delete_worker(worker_id: str):
        if worker_id in _mock_storage['workers']:
            del _mock_storage['workers'][worker_id]
    
    @staticmethod
    def create_shift(shift_data: dict):
        global _shift_counter
        shift_id = str(_shift_counter)
        _shift_counter += 1
        shift_data['id'] = shift_id
        _mock_storage['shifts'][shift_id] = shift_data
        return shift_data
    
    @staticmethod
    def get_shift(shift_id: str):
        return _mock_storage['shifts'].get(shift_id)
    
    @staticmethod
    def list_shifts(worker_id: Optional[str] = None):
        shifts = list(_mock_storage['shifts'].values())
        if worker_id:
            shifts = [s for s in shifts if s.get('worker_id') == worker_id]
        return shifts
    
    @staticmethod
    def delete_shift(shift_id: str):
        if shift_id in _mock_storage['shifts']:
            del _mock_storage['shifts'][shift_id]
    
    @staticmethod
    def get_shifts_for_worker_in_range(worker_id: str, start: datetime, end: datetime):
        shifts = [s for s in _mock_storage['shifts'].values() if s.get('worker_id') == worker_id]
        overlapping = []
        
        for s in shifts:
            s_start = s['start_datetime']
            s_end = s['end_datetime']
            
            # Ensure datetime objects
            if isinstance(s_start, str):
                s_start = datetime.fromisoformat(s_start.replace('Z', '+00:00'))
            if isinstance(s_end, str):
                s_end = datetime.fromisoformat(s_end.replace('Z', '+00:00'))
            
            # Check overlap: (StartA <= EndB) and (EndA >= StartB)
            if s_start < end and s_end > start:
                overlapping.append(s)
        
        return overlapping
