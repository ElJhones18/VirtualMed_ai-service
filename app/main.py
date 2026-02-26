from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import structlog

from app.routers import health

# ---------- Logging estructurado ----------
structlog.configure(
    processors=[
        structlog.processors.TimeStamper(fmt="iso"),
        structlog.processors.JSONRenderer()
    ]
)

logger = structlog.get_logger()

# ---------- App ----------
app = FastAPI(
    title="VirtualMed AI Service",
    version="1.0.0"
)

# ---------- CORS ----------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # en producción restringir
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ---------- Routers ----------
app.include_router(health.router)

@app.on_event("startup")
async def startup():
    logger.info("AI Service started")

@app.on_event("shutdown")
async def shutdown():
    logger.info("AI Service stopped")