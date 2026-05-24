"""Application entry point for BizGenius."""

import uvicorn
from fastapi import FastAPI
from app.api.routes import router

app = FastAPI(
    title="BizGenius API",
    description="AI Business Intelligence Platform",
    version="1.0.0",
)

app.include_router(router)


@app.get("/health")
async def health():
    return {"status": "healthy", "service": "bizgenius"}


def main():
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)


if __name__ == "__main__":
    main()
