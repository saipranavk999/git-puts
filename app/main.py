from fastapi import FastAPI

from app.config import settings
from app.database import Base, SessionLocal, engine
from app.routers import auth, cart, categories, orders, products
from app.seed import seed_demo_data

app = FastAPI(title=settings.app_name)


@app.on_event("startup")
def startup_event():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        seed_demo_data(db)
    finally:
        db.close()


@app.get("/health")
def healthcheck():
    return {"status": "ok"}


app.include_router(auth.router)
app.include_router(categories.router)
app.include_router(products.router)
app.include_router(cart.router)
app.include_router(orders.router)
