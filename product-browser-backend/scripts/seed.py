import random
import time
from datetime import datetime, UTC

from faker import Faker

from app.database import SessionLocal
from app.models import Product

fake = Faker()

categories = [
    "Electronics",
    "Fashion",
    "Books",
    "Home",
    "Sports",
    "Beauty",
    "Toys",
    "Groceries"
]

TOTAL_PRODUCTS = 200000
BATCH_SIZE = 1000


def generate_products(count):
    products = []

    for _ in range(count):
        products.append(
            Product(
                name=f"{fake.word().title()} {fake.word().title()} {random.randint(100000,999999)}",
                category=random.choice(categories),
                price=round(random.uniform(100, 50000), 2),
                created_at=datetime.now(UTC),
                updated_at=datetime.now(UTC)
            )
        )

    return products


def seed():
    db = SessionLocal()

    try:
        existing = db.query(Product).count()
        inserted = existing

        print(f"\n📦 Current products in database: {existing}")

        if existing >= TOTAL_PRODUCTS:
            print("✅ Database already contains 200000 or more products.")
            return

        start_time = time.time()

        while inserted < TOTAL_PRODUCTS:

            batch_size = min(BATCH_SIZE, TOTAL_PRODUCTS - inserted)

            products = generate_products(batch_size)

            db.bulk_save_objects(products)
            db.commit()

            inserted += batch_size

            print(f"✅ {inserted}/{TOTAL_PRODUCTS} products inserted")

        elapsed = time.time() - start_time

        print("\n🎉 Seeding completed successfully!")
        print(f"⏱ Time taken: {elapsed:.2f} seconds")

    except Exception as e:
        db.rollback()
        print("\n❌ Error occurred:")
        print(e)

    finally:
        db.close()


if __name__ == "__main__":
    seed()