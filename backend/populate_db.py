from sqlalchemy import create_enginefrom sqlalchemy import create_engine      # Main categories

from sqlalchemy.orm import sessionmaker    electronics = Category(name="Electronics", slug="electronics", sort_order=1, icon="electronics")

from backend.models import Base, User, Category, Listing, ListingImage, ListingReport, Order    furniture = Category(name="Furniture", slug="furniture", sort_order=2, icon="furniture")

from datetime import datetime    kitchen = Category(name="Kitchen & Dining", slug="kitchen-dining", sort_order=3, icon="kitchen")

import os    clothing = Category(name="Clothing", slug="clothing", sort_order=4, icon="clothing")thing = Category(name="Clothing", slug="clothing", sort_order=4, icon="🧥")

from    telescopes =    sleeping_mats = Category(name="Sleeping Mats", slug="sleeping-mats", sort_order=7, icon="🛌", parent=furniture)Category(name="Tele        athletes = Category(name="Athletes", slug="athletes", sort_order=8, icon="🏃", parent=clothing)hoes = Category(name="Shoes & Boots", slug="shoes-boots", sort_order=4, icon="👢", parent=clothing)copes", slug="telescopes", sort_order=4, icon="🔭", parent=electronics)sqlalchemy.orm import sess    camping_stove = Category(name="Camping Stove", slug="camping-stove", sort_order=6, icon="🔥", parent=kitchen)onmaker

def main():from backend.models import Base, User, Category, Listing, ListingImage, ListingReport, Order

    DATABASE_URL = f"sqlite:///{os.path.abspath('marketplace.db')}"from datetime import datetime

    engine = create_engine(DATABASE_URL)

    Base.metadata.create_all(engine)import os

    Session = sessionmaker(bind=engine)

    session = Session()DATABASE_URL = f"sqlite:///{os.path.abspath('marketplace.db')}"

import os

    # Create categories with simple icons

    electronics = Category(name="Electronics", slug="electronics", sort_order=1, icon="E")DATABASE_URL = f"sqlite:///{os.path.abspath('marketplace.db')}"

    furniture = Category(name="Furniture", slug="furniture", sort_order=2, icon="F")engine = create_engine(DATABASE_URL)

    kitchen = Category(name="Kitchen", slug="kitchen", sort_order=3, icon="K")Base.metadata.create_all(engine)  # Create all tables

    clothing = Category(name="Clothing", slug="clothing", sort_order=4, icon="C")Session = sessionmaker(bind=engine)

session = Session()

    # Add them to get their IDs

    session.add_all([electronics, furniture, kitchen, clothing])def main():

    session.commit()    # Create example users

    user1 = User(

    # Create example user        email="alice@example.com",

    user = User(        password_hash="hashed_pw1",

        email="test@example.com",        email_verified=True,

        password_hash="test123",        name="Alice",

        email_verified=True,        city="Gothenburg",

        name="Test User",        avatar_url="https://example.com/avatar1.png"

        city="Gothenburg"    )

    )    user2 = User(

    session.add(user)        email="bob@example.com",

    session.commit()        password_hash="hashed_pw2",

        email_verified=False,

    print("Database populated with basic data")        name="Bob",

        city="Stockholm",

if __name__ == "__main__":        avatar_url="https://example.com/avatar2.png"

    main()    )
    session.add_all([user1, user2])
    session.commit()

    # Create example categories
    # Main categories
    electronics = Category(name="Electronics", slug="electronics", sort_order=1, icon="💻")
    furniture = Category(name="Furniture", slug="furniture", sort_order=2, icon="🛋️")
    kitchen = Category(name="Kitchen & Dining", slug="kitchen-dining", sort_order=3, icon="🍽️")
    clothing = Category(name="Clothing", slug="clothing", sort_order=4, icon="�")
    
    # Electronics subcategories
    portable_chargers = Category(name="Portable Chargers", slug="portable-chargers", sort_order=1, icon="🔋", parent=electronics)
    phone_covers = Category(name="Phone Covers", slug="phone-covers", sort_order=2, icon="📱", parent=electronics)
    cameras = Category(name="Cameras", slug="cameras", sort_order=3, icon="📸", parent=electronics)
    telescopes = Category(name="Telescopes", slug="telescopes", sort_order=4, icon="�", parent=electronics)
    smart_watches = Category(name="Smart Watches", slug="smart-watches", sort_order=5, icon="⌚", parent=electronics)
    gps_trackers = Category(name="GPS Trackers", slug="gps-trackers", sort_order=6, icon="📍", parent=electronics)
    speakers = Category(name="Speakers", slug="speakers", sort_order=7, icon="🔊", parent=electronics)
    vacuums = Category(name="Vacuums", slug="vacuums", sort_order=8, icon="🧹", parent=electronics)
    flash_lights = Category(name="Flash Lights", slug="flash-lights", sort_order=9, icon="🔦", parent=electronics)
    radios = Category(name="Radios", slug="radios", sort_order=10, icon="📻", parent=electronics)
    portable_fridge = Category(name="Portable Fridge", slug="portable-fridge", sort_order=11, icon="❄️", parent=electronics)
    
    # Furniture subcategories
    couch = Category(name="Couch", slug="couch", sort_order=1, icon="🛋️", parent=furniture)
    chairs = Category(name="Chairs", slug="chairs", sort_order=2, icon="💺", parent=furniture)
    tables = Category(name="Tables", slug="tables", sort_order=3, icon="🪑", parent=furniture)
    hammocks = Category(name="Hammocks", slug="hammocks", sort_order=4, icon="🏕️", parent=furniture)
    tent = Category(name="Tent", slug="tent", sort_order=5, icon="⛺", parent=furniture)
    sleeping_bags = Category(name="Sleeping Bags", slug="sleeping-bags", sort_order=6, icon="🛏️", parent=furniture)
    sleeping_mats = Category(name="Sleeping Mats", slug="sleeping-mats", sort_order=7, icon="�️", parent=furniture)
    mosquito_net = Category(name="Mosquito Net", slug="mosquito-net", sort_order=8, icon="🦟", parent=furniture)
    shelf = Category(name="Portable Shelf Wreck", slug="portable-shelf", sort_order=9, icon="🗄️", parent=furniture)
    storage = Category(name="Storage Cabinets", slug="storage-cabinets", sort_order=10, icon="🗄️", parent=furniture)
    
    # Kitchen & Dining subcategories
    cutlery = Category(name="Cutlery", slug="cutlery", sort_order=1, icon="🍴", parent=kitchen)
    plates = Category(name="Plates", slug="plates", sort_order=2, icon="🍽️", parent=kitchen)
    knives = Category(name="Knives", slug="knives", sort_order=3, icon="🔪", parent=kitchen)
    storm_kitchen = Category(name="Storm Kitchen", slug="storm-kitchen", sort_order=4, icon="🏕️", parent=kitchen)
    cooking_pots = Category(name="Cooking Pots", slug="cooking-pots", sort_order=5, icon="🥘", parent=kitchen)
    camping_stove = Category(name="Camping Stove", slug="camping-stove", sort_order=6, icon="�", parent=kitchen)
    cups = Category(name="Cups", slug="cups", sort_order=7, icon="☕", parent=kitchen)
    thermos = Category(name="Thermos", slug="thermos", sort_order=8, icon="🫖", parent=kitchen)
    coolers = Category(name="Coolers", slug="coolers", sort_order=9, icon="❄️", parent=kitchen)
    
    # Clothing subcategories
    shirts = Category(name="Shirts", slug="shirts", sort_order=1, icon="👔", parent=clothing)
    pants = Category(name="Pants", slug="pants", sort_order=2, icon="👖", parent=clothing)
    sweaters = Category(name="Sweaters", slug="sweaters", sort_order=3, icon="🧥", parent=clothing)
    shoes = Category(name="Shoes & Boots", slug="shoes-boots", sort_order=4, icon="�", parent=clothing)
    thermal = Category(name="Thermal Underwear", slug="thermal-underwear", sort_order=5, icon="🌡️", parent=clothing)
    wools = Category(name="Wools", slug="wools", sort_order=6, icon="🧶", parent=clothing)
    bathing = Category(name="Bathing", slug="bathing", sort_order=7, icon="🩲", parent=clothing)
    athletes = Category(name="Athletes", slug="athletes", sort_order=8, icon="�", parent=clothing)
    tshirts = Category(name="T-shirts", slug="t-shirts", sort_order=9, icon="👕", parent=clothing)
    socks = Category(name="Socks", slug="socks", sort_order=10, icon="🧦", parent=clothing)
    beenies = Category(name="Beenies", slug="beenies", sort_order=11, icon="🧢", parent=clothing)
    hoodies = Category(name="Hoodies", slug="hoodies", sort_order=12, icon="🧥", parent=clothing)
    sunglasses = Category(name="Sun Glasses", slug="sun-glasses", sort_order=13, icon="🕶️", parent=clothing)
    gloves = Category(name="Gloves", slug="gloves", sort_order=14, icon="🧤", parent=clothing)
    goggles = Category(name="Goggles", slug="goggles", sort_order=15, icon="🥽", parent=clothing)
    
    session.add_all([
        electronics, furniture, kitchen, clothing,  # Main categories
        portable_chargers, phone_covers, cameras, telescopes, smart_watches, gps_trackers, speakers, 
        vacuums, flash_lights, radios, portable_fridge,  # Electronics subcategories
        couch, chairs, tables, hammocks, tent, sleeping_bags, sleeping_mats, mosquito_net, shelf, 
        storage,  # Furniture subcategories
        cutlery, plates, knives, storm_kitchen, cooking_pots, camping_stove, cups, thermos, 
        coolers,  # Kitchen subcategories
        shirts, pants, sweaters, shoes, thermal, wools, bathing, athletes, tshirts, socks, beenies,
        hoodies, sunglasses, gloves, goggles  # Clothing subcategories
    ])
    session.commit()

    # Create example listings
    listing1 = Listing(
        user_id=user1.id,
        title="iPhone 13 Pro",
        description="A barely used iPhone 13 Pro, 128GB, graphite.",
        price_sek=9000,
        condition="like_new",
        category_id=phone_covers.id,
        city="Gothenburg",
        latitude=57.7089,
        longitude=11.9746,
        status="published",
        slug="iphone-13-pro",
        canonical_url="https://example.com/listings/iphone-13-pro",
        published_at=datetime.utcnow()
    )
    listing2 = Listing(
        user_id=user2.id,
        title="Sofa, 3-seater",
        description="Comfortable 3-seater sofa, blue fabric.",
        price_sek=1500,
        condition="good",
        category_id=couch.id,
        city="Stockholm",
        latitude=59.3293,
        longitude=18.0686,
        status="published",
        slug="sofa-3-seater",
        canonical_url="https://example.com/listings/sofa-3-seater",
        published_at=datetime.utcnow()
    )
    session.add_all([listing1, listing2])
    session.commit()

    # Add images to listings
    img1 = ListingImage(
        listing_id=listing1.id,
        url_full="https://example.com/images/iphone-full.jpg",
        url_card="https://example.com/images/iphone-card.jpg",
        url_thumb="https://example.com/images/iphone-thumb.jpg",
        blurhash="LKO2?U%2Tw=w]~RBVZRi};RPxuwH",
        sort_order=1
    )
    img2 = ListingImage(
        listing_id=listing2.id,
        url_full="https://example.com/images/sofa-full.jpg",
        url_card="https://example.com/images/sofa-card.jpg",
        url_thumb="https://example.com/images/sofa-thumb.jpg",
        blurhash="L5H2EC=PM+yV0g-mq.wG9c010J}I",
        sort_order=1
    )
    session.add_all([img1, img2])
    session.commit()

    # Add a report
    report1 = ListingReport(
        listing_id=listing2.id,
        reporter_id=user1.id,
        reason_code="prohibited",
        note="This listing violates the rules.",
    )
    session.add(report1)
    session.commit()

    # Add an order
    order1 = Order(
        buyer_id=user2.id,
        seller_id=user1.id,
        listing_id=listing1.id,
        amount_sek=9000,
        delivery_type="pickup",
        delivery_address_line1="Main Street 1",
        delivery_address_postal="41101",
        delivery_address_city="Gothenburg",
        delivery_address_country="Sweden",
        status="created"
    )
    session.add(order1)
    session.commit()

    print("Database populated with example data.")

if __name__ == "__main__":
    main()