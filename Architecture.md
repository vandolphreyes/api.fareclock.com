# Architecture: FareClock API

## 1. System Overview
The API is a stateless microservice built with FastAPI. It interacts with Google Cloud Datastore for persistence and is deployed as a containerized application on Cloud Run.

## 2. Architecture Diagram

```mermaid
graph TD
    Client[Frontend / API Client] -->|HTTPS| CloudRun[Cloud Run Service]
    subgraph "FareClock API Container"
        FastAPI[FastAPI App]
        Validation[Validation Logic]
        Repo[Data Repository]
    end
    CloudRun --> FastAPI
    FastAPI --> Validation
    Validation --> Repo
    Repo -->|gRPC| Datastore[(Google Cloud Datastore)]
```

## 3. Directory Structure
```
api.fareclock.com/
├── main.py              # Application entry point
├── database.py          # Datastore connection handling
├── models.py            # Pydantic models for request/response
├── repositories.py      # CRUD logic for Workers, Shifts, Settings
├── services.py          # Business logic (Validation)
├── routers/             # API Route definitions
│   ├── settings.py
│   ├── workers.py
│   └── shifts.py
├── tests/               # Pytest suite
├── seed.py              # Database seeder script
├── Dockerfile           # Cloud Run container config
└── requirements.txt     # Python dependencies
```

## 4. Data Model (Datastore Entities)

### Kind: `GlobalSettings`
- Key: `global` (Fixed ID)
- Properties:
  - `preferred_timezone`: String

### Kind: `Worker`
- Key: Auto-generated ID
- Properties:
  - `name`: String

### Kind: `Shift`
- Key: Auto-generated ID
- Properties:
  - `worker_id`: String (Indexed)
  - `start_datetime`: DateTime (UTC)
  - `end_datetime`: DateTime (UTC)
  - `duration`: Float

## 5. Sequence Diagram: Create Shift

```mermaid
sequenceDiagram
    participant Client
    participant API
    participant DB as Datastore

    Client->>API: POST /shifts (worker_id, start, end)
    API->>API: Validate start < end
    API->>API: Calculate duration
    alt Duration > 12h
        API-->>Client: 400 Bad Request
    else Duration OK
        API->>DB: Query shifts for worker_id in time range
        DB-->>API: List of overlapping shifts
        alt Overlap Found
            API-->>Client: 409 Conflict (Overlap)
        else No Overlap
            API->>DB: Save Shift
            DB-->>API: Key
            API-->>Client: 201 Created (Shift JSON)
        end
    end
```
