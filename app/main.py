from fastapi import FastAPI
from app.api import chemicals, inventory_logs
from app.database import settings

app = FastAPI(
    title="SDS Chemical Inventory & Reporting System",
    description="Mini backend project for managing chemical inventory with SDS tracking",
    version="1.0.0"
)

# Include routers
app.include_router(chemicals.router)
app.include_router(inventory_logs.router)

@app.get("/")
async def root():
    return {
        "message": "SDS Chemical Inventory & Reporting System",
        "environment": settings.environment,
        "status": "running"
    }

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)