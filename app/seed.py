from sqlalchemy.orm import Session

from app.models import Category, Product, User
from app.security import hash_password


def seed_demo_data(db: Session):
    if db.query(User).count() == 0:
        admin = User(
            email="admin@amazonclone.dev",
            full_name="Admin User",
            password_hash=hash_password("AdminPass123!"),
            role="admin",
        )
        db.add(admin)

    if db.query(Category).count() == 0:
        electronics = Category(name="Electronics", description="Phones, laptops, accessories")
        books = Category(name="Books", description="Fiction and non-fiction")
        db.add_all([electronics, books])
        db.flush()

        db.add_all(
            [
                Product(
                    name="Wireless Earbuds",
                    description="Noise cancelling earbuds",
                    price=79.99,
                    stock=100,
                    category_id=electronics.id,
                    image_url="https://example.com/earbuds.jpg",
                ),
                Product(
                    name="Python Web Development",
                    description="Build modern web backends",
                    price=34.5,
                    stock=50,
                    category_id=books.id,
                    image_url="https://example.com/book.jpg",
                ),
            ]
        )

    db.commit()
