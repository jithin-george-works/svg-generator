from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.v1.svg_router import router as svg_router

app = FastAPI(
    title="SVG Generator API",
    description="API for generating SVG images based on user input.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(svg_router, prefix="/api/v1/svg", tags=["SVG Generation"])


@app.get("/health", tags=["Root"])
def health_check():
    return {"status": "ok", "message": "SVG Generator Backend is running"}
