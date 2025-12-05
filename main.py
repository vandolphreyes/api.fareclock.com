from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers import settings, workers, shifts

app = FastAPI(title="FareClock API")

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, this should be the specific frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(settings.router)
app.include_router(workers.router)
app.include_router(shifts.router)

@app.get("/")
def read_root():
    return {"message": "FareClock API is running"}
