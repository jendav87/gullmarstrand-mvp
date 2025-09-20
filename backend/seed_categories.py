from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from backend.models import Category, Base

# Create database engine
DATABASE_URL = "sqlite:///marketplace.db"
engine = create_engine(DATABASE_URL)

# Create session
SessionLocal = sessionmaker(bind=engine)
session = SessionLocal()

# Create initial categories
categories = [
    Category(name="Electronics", slug="electronics", sort_order=1),
    Category(name="Vehicles", slug="vehicles", sort_order=2),
    Category(name="Home & Garden", slug="home-garden", sort_order=3),
    Category(name="Fashion", slug="fashion", sort_order=4),
    Category(name="Sports & Leisure", slug="sports-leisure", sort_order=5)
]

# Add categories to session
for category in categories:
    session.add(category)

# Commit changes
session.commit()