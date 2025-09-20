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

def serialize_category(category):
    """Helper function to serialize a category and its children"""
    return {
        "id": category.id,
        "name": category.name,
        "slug": category.slug,
        "sort_order": category.sort_order,
        "icon": category.icon,
        "children": [serialize_category(child) for child in category.children]
    }

@router.get("/")
def get_category_tree(db: Session = Depends(get_db)):
    """Get full category hierarchy"""
    try:
        root_categories = db.query(Category).filter(
            Category.parent_id == None
        ).order_by(Category.sort_order).all()
        
        if not root_categories:
            return []
            
        return [serialize_category(category) for category in root_categories]
    except Exception as e:
        print(f"Error getting categories: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/{slug}")
def get_category(slug: str, db: Session = Depends(get_db)):
    """Get category details including breadcrumb path"""
    category = db.query(Category).filter(
        Category.slug == slug
    ).first()
    if not category:
        raise HTTPException(status_code=404, detail="Category not found")
    return category
