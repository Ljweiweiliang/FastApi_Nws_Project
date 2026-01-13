from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import func, select
from models.news import Category,News






#获取新闻种类
async def get_categories(db:AsyncSession,skip:int=0,limit:int=100):
    stmt = select(Category).offset(skip).limit(limit)
    result = await db.execute(stmt)
    return result.scalars().all()


#获取某个种类的所有数据
async def get_news_list(db:AsyncSession,category_id:int,skip:int=0,limit:int=10):
    stmt = select(News).where(News.category_id==category_id).offset(skip).limit(limit)
    result = await db.execute(stmt)
    return result.scalars().all()


#获取某个种类的数据数目
async def get_news_count(db:AsyncSession,category_id:int):
    stmt = select(func.count(News.id)).where(News.category_id==category_id)
    result  = await db.execute(stmt)
    return result.scalar_one()


#获取某个种类的某个新闻详细数据
async def get_news_detail(db:AsyncSession,news_id:int):
    stmt = select(News).where(News.id == news_id)
    result = await db.execute(stmt)
    return result.scalar_one_or_none()

#获取某个新闻呢点击量并且加一
async def increase_news_view(db:AsyncSession,news_id:int):
    stmt=select(News).where(News.id==news_id)
    result = await db.execute(stmt)
    news = result.scalar_one()
    news.views +=1
    await db.commit()


#获取同种类相关推荐
async def get_related_news(db:AsyncSession,news_id:int,category_id:int,limit:int=5):
    stmt = select(News).where(News.category_id == category_id,News.id!=news_id).order_by(News.views.desc(),News.publish_time.desc()).limit(limit)
    result = await db.execute(stmt)
    return result.scalars().all()