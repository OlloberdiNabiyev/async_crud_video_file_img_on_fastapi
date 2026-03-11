from fastapi import FastAPI,Depends,HTTPException,UploadFile,Form
from sqlalchemy.ext.asyncio import AsyncSession
import uvicorn
from typing import Optional

from database import engine,Base,get_db
from schemas import CategoryCreate,CategoryResponse,NewsCreate,NewsResponse 
import crud
app = FastAPI()

async def init_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

@app.on_event("startup")
async def startup():
    await init_db()
    


@app.get('/categories/',response_model=list[CategoryResponse])
async def get_categories(db: AsyncSession = Depends(get_db)):
    return await crud.read_categories(db)

@app.post('/categories/',response_model=CategoryResponse)
async def post_categories(category: CategoryCreate,db:AsyncSession = Depends(get_db)):
    return await crud.add_categories(category,db)

@app.get('/categories/{category_id}/',response_model=CategoryResponse)
async def get_category(category_id: int,db:AsyncSession = Depends(get_db)):
    return await crud.read_category(category_id,db)

@app.put('/categories/{category_id}/',response_model=CategoryResponse)
async def put_category(category_id: int, new_category: CategoryCreate,db: AsyncSession = Depends(get_db)):
    return await crud.update_category(category_id,new_category,db)

@app.delete('/categories/{category_id}' )
async def del_category(category_id: int, db: AsyncSession = Depends(get_db)):
    return await crud.delete_category(category_id,db)
    


@app.get('/news/',response_model=list[NewsResponse])
async def get_news(db: AsyncSession = Depends(get_db)):
    return await crud.read_news(db)

@app.post('/news/',response_model=NewsResponse)
async def post_news(
    title: str = Form(...),
    description: str = Form(...),
    category_id: int = Form(...),
    db:AsyncSession = Depends(get_db), 
    image: Optional[UploadFile] = None,
    video: Optional[UploadFile] = None,
    file: Optional[UploadFile] = None
    ):
    news = NewsCreate(title=title, description=description, category_id = category_id)
    return await crud.add_news(news, db, image=image, video=video)

@app.get('/news/{news_id}/',response_model=NewsResponse)
async def get_news(news_id:int,db:AsyncSession = Depends(get_db)):
    return await crud.read_new(news_id,db)

@app.put('/news/{news_id}/',response_model=NewsResponse)
async def put_news(news_id: int, new_news: NewsCreate,db: AsyncSession = Depends(get_db)):
    return await crud.update_news(news_id,new_news,db)

@app.delete('/news/{news_id}' )
async def del_news(news_id: int, db: AsyncSession = Depends(get_db)):
    return await crud.delete_news(news_id,db)

if __name__ == '__main__': 
    uvicorn.run(app)