from sqlalchemy.orm import Session
from app.models import Product


def get_products(
    db: Session,
    cursor: int = 0,
    page_size: int = 20,
    category: str | None = None,
    search: str | None = None,
):
    query = db.query(Product)

    if cursor:
        query = query.filter(Product.id > cursor)

    if category:
        query = query.filter(Product.category == category)

    if search:
        query = query.filter(Product.name.ilike(f"%{search}%"))

    products = (
        query.order_by(Product.id)
        .limit(page_size + 1)
        .all()
    )

    has_next = len(products) > page_size

    if has_next:
        next_cursor = products[page_size - 1].id
        products = products[:page_size]
    else:
        next_cursor = None

    return {
        "items": products,
        "next_cursor": next_cursor,
        "has_next": has_next,
    }