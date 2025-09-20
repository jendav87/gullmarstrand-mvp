from fastapi import FastAPI
from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse

from backend.models import Base
from backend.listings import router as listings_router
from backend.auth import router as auth_router
from backend.marketplace import router as marketplace_router
from backend.categories import router as categories_router  # Add this line

import os

DATABASE_URL = f"sqlite:///{os.path.abspath('marketplace.db')}"
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(bind=engine)

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(listings_router)
app.include_router(auth_router)
app.include_router(marketplace_router)
app.include_router(categories_router)  # Add this line

@app.get("/", response_class=HTMLResponse)
def root():
    return """
    <html>
        <head><title>Marketplace API</title></head>
        <head><title>Marketplace API</title></head>
        <body>
            <h1>Welcome to the Marketplace API</h1>
            <p>Available endpoints:</p>
            <ul>
                <li>Authentication: /auth/*</li>
                <li>Categories: /categories/*</li>
                <li>Listings: /listings/*</li>
                <li>Marketplace: /marketplace/*</li>
            </ul>
            <p>Check out the <a href='/docs'>API documentation</a> for details.</p>
        </body>
    </html>
    """

@app.on_event("startup")
def on_startup():
    Base.metadata.create_all(bind=engine)