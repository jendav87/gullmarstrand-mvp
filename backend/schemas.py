from pydantic import BaseModel
from typing import List, Optional

class CategoryBase(BaseModel):
    name: str
    slug: str
    sort_order: int = 0
    icon: Optional[str] = None

class CategoryCreate(CategoryBase):
    parent_id: Optional[int] = None

class CategoryTree(CategoryBase):
    id: int
    children: List['CategoryTree'] = []
    
    class Config:
        from_attributes = True

CategoryTree.model_rebuild()  # Required for self-referential models

class CategoryBreadcrumb(BaseModel):
    id: int
    name: str
    slug: str

class CategoryDetail(CategoryBase):
    id: int
    parent: Optional[CategoryBase] = None
    breadcrumb: List[CategoryBreadcrumb] = []
    children: List[CategoryBase] = []

    class Config:
        from_attributes = True