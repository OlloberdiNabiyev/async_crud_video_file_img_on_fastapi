from sqlalchemy.orm import mapped_column,Mapped,relationship
from sqlalchemy import String,INTEGER,ForeignKey
from typing import Optional
from database import Base

class Category(Base):
    __tablename__ = 'Categories'
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String)
    news: Mapped[list["News"]] = relationship("News", back_populates="category")

class News(Base):
    __tablename__ = 'news'
    
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(150))
    description: Mapped[str] = mapped_column(String)
    image: Mapped[Optional[str]] = mapped_column(nullable=True)
    video: Mapped[Optional[str]] = mapped_column(nullable=True)
    video: Mapped[Optional[str]] = mapped_column(nullable=True)

    category_id: Mapped[int] = mapped_column(ForeignKey('Categories.id'))


    category: Mapped["Category"] = relationship("Category", back_populates="news")