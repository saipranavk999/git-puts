# Amazon Clone Backend (FastAPI)

This repository now includes a complete e-commerce backend inspired by core Amazon flows:

- User registration and login with JWT auth
- Admin-only category and product management
- Product catalog listing and search
- Authenticated shopping cart operations
- Checkout flow that creates orders and order items
- SQLite persistence via SQLAlchemy
- Demo data seeding on startup (including an admin account)

## Tech Stack

- FastAPI
- SQLAlchemy ORM
- JWT (`python-jose`)
- Password hashing (`passlib` + bcrypt)
- SQLite (default)

## Quick Start

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload
```

Open Swagger docs at `http://127.0.0.1:8000/docs`.

## Demo Credentials

The seed script creates this admin user at startup:

- Email: `admin@amazonclone.dev`
- Password: `AdminPass123!`

Use `/auth/login` with `username` set to email to get a Bearer token.

## API Overview

- `POST /auth/register` — create customer account
- `POST /auth/login` — receive JWT token
- `GET /categories/` — list categories
- `POST /categories/` — create category (admin)
- `GET /products/` — list/search products
- `GET /products/{product_id}` — get single product
- `POST /products/` — create product (admin)
- `PATCH /products/{product_id}` — update product (admin)
- `DELETE /products/{product_id}` — delete product (admin)
- `GET /cart/` — view current user cart
- `POST /cart/items` — add item to cart
- `DELETE /cart/items/{item_id}` — remove cart item
- `GET /orders/` — list current user orders
- `POST /orders/checkout` — create order from cart

## Notes

- This implementation is production-oriented structure, but still a starter clone backend.
- For production, add migrations (Alembic), robust payment integration, address books, shipping providers, taxes, rate limiting, and observability.
