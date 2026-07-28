import uvicorn
from fastapi import FastAPI

from src.api.location_router import router as location_router

app = FastAPI()

app.include_router(location_router)

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8080)