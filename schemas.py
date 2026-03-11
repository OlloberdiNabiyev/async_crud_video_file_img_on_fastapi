from pydantic import BaseModel
from typing import Optional
class CategoryCreate(BaseModel):
    name: str

class CategoryResponse(CategoryCreate):
    id: int

    class Config:
        from_attributes = True

    
class NewsCreate(BaseModel):
    title: str
    description: str
    category_id: int
    image: Optional[str] = None
    video: Optional[str] = None 
    file: Optional[str] = None 


class NewsResponse(NewsCreate):
    id: int
    
    class Config:
        from_attributes = True