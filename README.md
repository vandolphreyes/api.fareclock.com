# FareClock API

The backend service for the FareClock Shift Management System.

## Overview
This is a Python FastAPI application that provides RESTful endpoints for managing workers and shifts. It is designed to be deployed on Google Cloud Run and uses Google Cloud Datastore for persistence.

## Documentation
- **[PRD](./PRD.md)**: Product Requirements.
- **[Architecture](./Architecture.md)**: System Design and Diagrams.

## Setup & Local Development

### Prerequisites
- Python 3.11+
- Google Cloud SDK (for Datastore Emulator)

### Installation
1. Create a virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

### Running Locally
```bash
uvicorn main:app --reload
```
The API will be available at `http://localhost:8000`.

## Testing
```bash
export PYTHONPATH=$PYTHONPATH:.
pytest -v
```

## Deployment
This service is configured for deployment on Google Cloud Run.
```bash
gcloud run deploy fareclock-api --source . --region us-central1
```
