from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from routers.house_router import router as house_router

app = FastAPI(title="AIOS API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(house_router)


@app.get("/")
def root():
    return {"status": "ok"}
