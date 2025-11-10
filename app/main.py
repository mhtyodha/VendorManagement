"""
Main FastAPI application entry point
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config import settings
from app.database import engine, Base
from app.routes import auth, vendors, services
from app.scheduler import scheduler

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Vendor Management System",
    description="A comprehensive vendor and contract management API",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth.router, prefix="/auth", tags=["Authentication"])
app.include_router(vendors.router, prefix="/vendors", tags=["Vendors"])
app.include_router(services.router, prefix="/services", tags=["Services"])

# Start scheduler on app startup
@app.on_event("startup")
async def startup_event():
    scheduler.start()
    print("Scheduler started")

@app.on_event("shutdown")
async def shutdown_event():
    scheduler.shutdown()
    print("Scheduler stopped")

@app.get("/")
async def root():
    return {
        "message": "Vendor Management System API",
        "version": "1.0.0",
        "docs": "/docs"
    }

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

