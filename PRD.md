# Product Requirements Document (PRD): FareClock API

## 1. Introduction
The FareClock API is the backend service for the FareClock Shift Management System. It provides RESTful endpoints to manage workers, shifts, and global settings, ensuring data integrity and business rule enforcement.

## 2. Objectives
- Serve as the central source of truth for worker and shift data.
- Enforce strict validation rules (no overlapping shifts, max 12-hour duration).
- Persist data securely using Google Cloud Datastore.
- Provide a high-performance, scalable API using FastAPI and Cloud Run.

## 3. Key Features
- **Worker Management**: Create, list, update, delete workers.
- **Shift Management**: Create, list, delete shifts.
- **Duration Calculation**: Automatically calculates shift duration in hours.
- **Validation**: Ensures shifts don't exceed 12 hours and don't overlap.
- **Settings**: Manage global settings like timezone.
- **Database Seeder**: Script to populate database with sample data (2025 schedule).
- **Mock Database**: In-memory database for local testing without GCP credentials.
- **Google Cloud Datastore**: Production-ready NoSQL database integration.

## 4. API Endpoints
### Workers
- `GET /workers/`: List all workers
- `POST /workers/`: Create a new worker
- `GET /workers/{worker_id}`: Get worker details
- `PUT /workers/{worker_id}`: Update worker
- `DELETE /workers/{worker_id}`: Delete worker

### Shifts
- `GET /shifts/`: List all shifts (optional filter by worker_id)
- `POST /shifts/`: Create a new shift (auto-calculates duration)
- `GET /shifts/{shift_id}`: Get shift details
- `DELETE /shifts/{shift_id}`: Delete shift

### Settings
- `GET /settings/`: Get global settings
- `PUT /settings/`: Update global settings

## 5. Functional Requirements

### 5.1. Settings Management
- **Endpoint**: `GET /settings`, `PUT /settings`
- **Data**: `preferred_timezone` (IANA string, e.g., "America/New_York").
- **Behavior**: The preferred timezone is a global setting used by the frontend to localize displays. The backend stores it but primarily operates on UTC or offset-aware datetimes.

### 5.2. Worker Management
- **Endpoints**: `GET /workers`, `POST /workers`, `GET /workers/{id}`, `PUT /workers/{id}`, `DELETE /workers/{id}`
- **Data**: `name` (string).
- **Behavior**: Standard CRUD operations.

### 5.3. Shift Management
- **Endpoints**: `GET /shifts`, `POST /shifts`, `GET /shifts/{id}`, `PUT /shifts/{id}`, `DELETE /shifts/{id}`
- **Data**:
  - `worker_id` (string, required)
  - `start_datetime` (ISO 8601 string, required)
  - `end_datetime` (ISO 8601 string, required)
  - `duration` (float, computed, read-only)
- **Validation Rules**:
  - **Overlap Check**: A new shift must not overlap with any existing shift for the same worker.
  - **Duration Check**: `end_datetime - start_datetime` must be <= 12 hours.
  - **Data Integrity**: `start_datetime` must be before `end_datetime`.

## 4. Technical Stack
- **Language**: Python 3.11+
- **Framework**: FastAPI
- **Database**: Google Cloud Datastore (Firestore in Datastore Mode)
- **Deployment**: Google Cloud Run
- **Testing**: Pytest

## 5. Non-Functional Requirements
- **Performance**: Response time < 200ms for standard CRUD operations.
- **Scalability**: Auto-scale with Cloud Run.
- **Reliability**: 99.9% uptime.
