import uvicorn
from fastapi import FastAPI

from src.api.location_router import router as location_router

app = FastAPI()

app.include_router(location_router)

# health 체크 전용 경로는 /health로 따로 두는 게 관례
@app.get("/health")
def health_check():
    return {"status": "success"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8080)