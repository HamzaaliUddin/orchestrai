from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings

app = FastAPI(
    title= settings.APP_NAME,
    description= settings.APP_DESCRIPTION,
    version= settings.APP_VERSION
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)   

@app.get("/")

def home ():
    return {"message": "Welcome to the OrchestrAI API!"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}