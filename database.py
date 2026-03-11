import os
from sqlalchemy.ext.asyncio import async_sessionmaker,create_async_engine
from sqlalchemy.orm import DeclarativeBase

engine = create_async_engine('sqlite+aiosqlite:///./main.db')
Localsession = async_sessionmaker(engine)


class Base(DeclarativeBase):
    pass
async def get_db():
    async with Localsession() as session:
        yield session
 
MEDIA_DIR = 'media'
os.makedirs(MEDIA_DIR,exist_ok=True)