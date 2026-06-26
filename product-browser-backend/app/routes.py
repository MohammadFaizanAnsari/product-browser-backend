from typing import Optional

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.crud import get_products

router = APIRouter(tags=["Products"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/products")
def read_products(
    cursor: int = Query(
        default=0,
        ge=0,
        description="Last product ID received"
    ),
    page_size: int = Query(
        default=20,
        ge=1,
        le=100,
        description="Number of products per page (1-100)"
    ),
    category: Optional[str] = Query(
        default=None,
        description="Filter by category"
    ),
    search: Optional[str] = Query(
        default=None,
        description="Search product name"
    ),
    db: Session = Depends(get_db),
):
    return get_products(
        db=db,
        cursor=cursor,
        page_size=page_size,
        category=category,
        search=search,
    )