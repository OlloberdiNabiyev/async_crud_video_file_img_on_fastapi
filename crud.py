from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import HTTPException,UploadFile
from sqlalchemy import select
from pathlib import Path
import shutil

from database import MEDIA_DIR
from schemas import *
from models import Category,News



async def add_categories(category: CategoryCreate,db:AsyncSession):
    db_category = Category(**category.model_dump())
    db.add(db_category)
    await db.commit()
    await db.refresh(db_category)
    return db_category


async def read_category(category_id: int, db: AsyncSession):
    db_category = await db.execute(select(Category).where(Category.id == category_id))
    return db_category.scalars().first()


async def read_categories(db:AsyncSession):
    db_category = await db.execute(select(Category))
    return db_category.scalars()


async def update_category(category_id: int, new_category, db: AsyncSession):
    db_category = await read_category(category_id,db)
    if db_category:
        for key,value in new_category.__dict__.items():
            setattr(db_category,key,value)
        await db.commit()
        await db.refresh(db_category)
    return db_category


async def delete_category(category_id: int, db: AsyncSession):
    db_category = await read_category(category_id,db)
    if db_category:
        await db.delete(db_category)
        await db.commit()
        return {'message':'category deleted succesfully'}

    return {'message':'category not found'}





async def add_news(news: NewsCreate, db: AsyncSession, image: UploadFile = None,video: UploadFile = None,file: UploadFile = None):
    if image:
        image_extension = image.filename.lower().split('.')[-1]
        if image_extension not in ['jpg','png','bmp']:
            raise HTTPException(status_code=400,detail='only jpg png bmp files are allowed')

    if video:
        video_extension = video.filename.lower().split('.')[-1]

        if video_extension not in ['mp4','avi']:
            raise HTTPException(status_code=400,detail='only mp4 and avi files are allowed')

    if file:
        file_extension = file.filename.lower().split('.')[-1]

        if file_extension not in ['pdf']:
            raise HTTPException(status_code=400,detail='only pdf files are allowed')
    db_news = News(
    title=news.title,
    description=news.description,
    category_id=news.category_id
    )
    db.add(db_news)
    await db.commit()
    await db.refresh(db_news)
    if image:
        image_path = Path(MEDIA_DIR) / f'image_{db_news.id}_news.{image_extension}'
        with image_path.open('wb') as buffer:
            shutil.copyfileobj(image.file,buffer)
        db_news.image = str(image_path)
    

    if video:
        video_path = Path(MEDIA_DIR) / f'news_{db_news.id}_image.{video_extension}'
        with video_path.open('wb') as buffer:
            shutil.copyfileobj(video.file, buffer)
        db_news.video = str(video_path)
    
    

    if file:
        file_path = Path(MEDIA_DIR) / f'news_{db_news.id}_file.{file_extension}'
        with video_path.open('wb') as file_buffer:
            shutil.copyfileobj(file.file, file_buffer)
        db_news.file = str(file_path)
    
    await db.commit()
    await db.refresh(db_news)
    return db_news


async def read_new(news_id: int, db: AsyncSession):
    db_news = await db.execute(select(News).where(News.id == news_id))
    return db_news.scalars().first()


async def read_news(db:AsyncSession):
    db_news = await db.execute(select(News))
    return db_news.scalars()


async def update_news(news_id: int, new_news, db: AsyncSession):
    db_news = await read_news(news_id,db)
    if db_news:
        for key,value in new_news.__dict__.items():
            setattr(db_news,key,value)
        await db.commit()
        await db.refresh(db_news)
    return db_news


async def delete_news(news_id: int, db: AsyncSession):
    db_news = await read_news(news_id,db)
    if db_news:
        await db.delete(db_news)
        await db.commit()
        return {'message':'news deleted succesfully'}

    return {'message':'news not found'}


