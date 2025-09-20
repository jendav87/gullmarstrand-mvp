from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from backend.models import Base, User, Category
import os

def main():
    from backend.database import engine, SessionLocal
    Base.metadata.create_all(engine)
    session = SessionLocal()
    
    # Clear existing data
    session.query(Category).delete()

    # Create main categories with appropriate icons
    categories = {
        "electronics": Category(name="Electronics", slug="electronics", sort_order=1, icon="💻"),
        "furniture": Category(name="Furniture", slug="furniture", sort_order=2, icon="🛋"),
        "kitchen": Category(name="Kitchen & Dining", slug="kitchen-dining", sort_order=3, icon="🍽"),
        "clothing": Category(name="Clothing", slug="clothing", sort_order=4, icon="👕"),
        "fishing": Category(name="Fishing", slug="fishing", sort_order=5, icon="🎣"),
        "sports": Category(name="Sports", slug="sports", sort_order=6, icon="⚽"),
        "accessories": Category(name="Accessories", slug="accessories", sort_order=7, icon="🎒")
    }

    # Add main categories first
    session.add_all(categories.values())
    session.commit()

    # Define subcategories for each main category
    subcategories = [
        # Electronics
        Category(name="Portable Chargers", slug="portable-chargers", sort_order=1, parent=categories["electronics"]),
        Category(name="Phone Covers", slug="phone-covers", sort_order=2, parent=categories["electronics"]),
        Category(name="Cameras", slug="cameras", sort_order=3, parent=categories["electronics"]),
        Category(name="Telescopes", slug="telescopes", sort_order=4, parent=categories["electronics"]),
        Category(name="Smart Watches", slug="smart-watches", sort_order=5, parent=categories["electronics"]),
        Category(name="GPS Trackers", slug="gps-trackers", sort_order=6, parent=categories["electronics"]),
        Category(name="Speakers", slug="speakers", sort_order=7, parent=categories["electronics"]),
        Category(name="Vacuums", slug="vacuums", sort_order=8, parent=categories["electronics"]),
        Category(name="Flash Lights", slug="flash-lights", sort_order=9, parent=categories["electronics"]),
        Category(name="Radios", slug="radios", sort_order=10, parent=categories["electronics"]),
        Category(name="Portable Fridge", slug="portable-fridge", sort_order=11, parent=categories["electronics"]),

        # Furniture
        Category(name="Couch", slug="couch", sort_order=1, parent=categories["furniture"]),
        Category(name="Chairs", slug="chairs", sort_order=2, parent=categories["furniture"]),
        Category(name="Tables", slug="tables", sort_order=3, parent=categories["furniture"]),
        Category(name="Hammocks", slug="hammocks", sort_order=4, parent=categories["furniture"]),
        Category(name="Tent", slug="tent", sort_order=5, parent=categories["furniture"]),
        Category(name="Sleeping Bags", slug="sleeping-bags", sort_order=6, parent=categories["furniture"]),
        Category(name="Sleeping Mats", slug="sleeping-mats", sort_order=7, parent=categories["furniture"]),
        Category(name="Mosquito Net", slug="mosquito-net", sort_order=8, parent=categories["furniture"]),
        Category(name="Portable Shelf Wreck", slug="portable-shelf-wreck", sort_order=9, parent=categories["furniture"]),
        Category(name="Storage Cabinets", slug="storage-cabinets", sort_order=10, parent=categories["furniture"]),

        # Kitchen & Dining
        Category(name="Cutlery", slug="cutlery", sort_order=1, parent=categories["kitchen"]),
        Category(name="Plates", slug="plates", sort_order=2, parent=categories["kitchen"]),
        Category(name="Knives", slug="knives", sort_order=3, parent=categories["kitchen"]),
        Category(name="Storm Kitchen", slug="storm-kitchen", sort_order=4, parent=categories["kitchen"]),
        Category(name="Cooking Pots", slug="cooking-pots", sort_order=5, parent=categories["kitchen"]),
        Category(name="Camping Stove", slug="camping-stove", sort_order=6, parent=categories["kitchen"]),
        Category(name="Cups", slug="cups", sort_order=7, parent=categories["kitchen"]),
        Category(name="Thermos", slug="thermos", sort_order=8, parent=categories["kitchen"]),
        Category(name="Coolers", slug="coolers", sort_order=9, parent=categories["kitchen"]),

        # Clothing
        Category(name="Shirts", slug="shirts", sort_order=1, parent=categories["clothing"]),
        Category(name="Pants", slug="pants", sort_order=2, parent=categories["clothing"]),
        Category(name="Sweaters", slug="sweaters", sort_order=3, parent=categories["clothing"]),
        Category(name="Shoes & Boots", slug="shoes-boots", sort_order=4, parent=categories["clothing"]),
        Category(name="Thermal Underwear", slug="thermal-underwear", sort_order=5, parent=categories["clothing"]),
        Category(name="Wools", slug="wools", sort_order=6, parent=categories["clothing"]),
        Category(name="Bathing", slug="bathing", sort_order=7, parent=categories["clothing"]),
        Category(name="Athletes", slug="athletes", sort_order=8, parent=categories["clothing"]),
        Category(name="T-shirts", slug="t-shirts", sort_order=9, parent=categories["clothing"]),
        Category(name="Socks", slug="socks", sort_order=10, parent=categories["clothing"]),
        Category(name="Beanies", slug="beanies", sort_order=11, parent=categories["clothing"]),
        Category(name="Hoodies", slug="hoodies", sort_order=12, parent=categories["clothing"]),
        Category(name="Sun Glasses", slug="sun-glasses", sort_order=13, parent=categories["clothing"]),
        Category(name="Gloves", slug="gloves", sort_order=14, parent=categories["clothing"]),
        Category(name="Goggles", slug="goggles", sort_order=15, parent=categories["clothing"]),

        # Fishing
        Category(name="Fishing Spawn", slug="fishing-spawn", sort_order=1, parent=categories["fishing"]),
        Category(name="Hooks", slug="hooks", sort_order=2, parent=categories["fishing"]),
        Category(name="Baits", slug="baits", sort_order=3, parent=categories["fishing"]),
        Category(name="Fishing Rods", slug="fishing-rods", sort_order=4, parent=categories["fishing"]),
        Category(name="Accessories", slug="fishing-accessories", sort_order=5, parent=categories["fishing"]),

        # Sports
        Category(name="Hiking", slug="hiking", sort_order=1, parent=categories["sports"]),
        Category(name="Skiing", slug="skiing", sort_order=2, parent=categories["sports"]),
        Category(name="Climbing", slug="climbing", sort_order=3, parent=categories["sports"]),
        Category(name="Scuba Diving", slug="scuba-diving", sort_order=4, parent=categories["sports"]),
        Category(name="Golf", slug="golf", sort_order=5, parent=categories["sports"]),
        Category(name="Pedal", slug="pedal", sort_order=6, parent=categories["sports"]),
        Category(name="Rafting", slug="rafting", sort_order=7, parent=categories["sports"]),
        Category(name="Swimming", slug="swimming", sort_order=8, parent=categories["sports"]),
        Category(name="Sailing", slug="sailing", sort_order=9, parent=categories["sports"]),
        Category(name="Canooing", slug="canooing", sort_order=10, parent=categories["sports"]),
        Category(name="Surfing", slug="surfing", sort_order=11, parent=categories["sports"]),
        Category(name="Biking", slug="biking", sort_order=12, parent=categories["sports"]),
        Category(name="Hunting", slug="hunting", sort_order=13, parent=categories["sports"]),

        # Accessories
        Category(name="Firestarter", slug="firestarter", sort_order=1, parent=categories["accessories"]),
        Category(name="First Aid", slug="first-aid", sort_order=2, parent=categories["accessories"]),
        Category(name="Hiking Stick", slug="hiking-stick", sort_order=3, parent=categories["accessories"]),
        Category(name="Umbrellas", slug="umbrellas", sort_order=4, parent=categories["accessories"]),
        Category(name="Food", slug="food", sort_order=5, parent=categories["accessories"])
    ]

    session.add_all(subcategories)
    session.commit()
    print("Database populated with categories and subcategories.")

if __name__ == "__main__":
    main()
