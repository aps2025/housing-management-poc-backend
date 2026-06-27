from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database import Base, engine
from config import settings
from routes import auth, users, societies, apartments, roles, audit_logs

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Housing Management API",
    description="Backend API for Housing Management POC",
    version="1.0.0"
)

# CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth.router, prefix="/api/auth", tags=["auth"])
app.include_router(users.router, prefix="/api/users", tags=["users"])
app.include_router(societies.router, prefix="/api/societies", tags=["societies"])
app.include_router(apartments.router, prefix="/api/apartments", tags=["apartments"])
app.include_router(roles.router, prefix="/api/roles", tags=["roles"])
app.include_router(audit_logs.router, prefix="/api/audit-logs", tags=["audit"])

@app.get("/")
def read_root():
    return {
        "message": "Housing Management API",
        "version": "1.0.0",
        "docs": "/docs"
    }

@app.get("/health")
def health_check():
    return {"status": "healthy"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
