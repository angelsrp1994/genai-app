import uvicorn
from fastapi import FastAPI

from src.api.agents import router as agents_router

app = FastAPI()

app.include_router(agents_router)


@app.get("/health")
async def health():
    return {"status": "ok"}


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=3000)
