from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from loguru import logger
from contextlib import asynccontextmanager




# create fast api app instance
app = FastAPI(
    title="Daanguru FastAPI",
    description="A FastAPI application for Daanguru",
    version="1.0.0",
    contact={
        "name": "Daanguru Support",
        "email": "support@daanguru.com"
    }
)

# configure CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins for development, restrict in production
    allow_methods=["*"],  # Allow all HTTP methods
    allow_credentials=True,  # Allow cookies and authentication headers
    allow_headers=["*"],  # Allow all headers
)


@app.get("/")
async def root():
    logger.info("Root endpoint accessed")
    return {
        "message": "Welcome to Daanguru FastAPI!",
            "version": "1.0.0",
            "docs": "/docs",
            "rest_api": "/docs"
        }
