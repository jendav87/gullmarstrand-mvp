from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from backend.models import Category
from backend.database import SessionLocal
from sqlalchemy.orm import Session

# Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

router = APIRouter(prefix="/categories", tags=["categories"])

@router.get("/")
def get_category_tree(db: Session = Depends(get_db)):
    """Get full category hierarchy"""
    root_categories = db.query(Category).filter(
        Category.parent_id == None
    ).order_by(Category.sort_order).all()
    return root_categories

@router.get("/{slug}")
def get_category(slug: str, db: Session = Depends(get_db)):
    """Get category details including breadcrumb path"""
    category = db.query(Category).filter(
        Category.slug == slug
    ).first()
    if not category:
        raise HTTPException(status_code=404, detail="Category not found")
    return category
