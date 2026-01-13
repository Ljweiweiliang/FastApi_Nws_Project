from fastapi import APIRouter,Depends,Query
from crud import news
from config.db_conf import get_db
from sqlalchemy.ext.asyncio import AsyncSession
router = APIRouter(prefix="/api/news",tags=["news"])





#获取新闻分类
@router.get("/categories")
async def get_categories(db:AsyncSession=Depends(get_db),skip:int=0,limit:int=100,):
    categories = await news.get_categories(db,skip,limit)
    return {
        "data":categories
    }

#获取新闻某个分类的列表
@router.get("/list")
async def get_news(db:AsyncSession=Depends(get_db),category_id:int=Query(...,alias="categoryId"),page:int=1,page_size:int=Query(10,alias="pageSize",le=100)):
    offset = (page-1)*page_size
    news_list = await news.get_news_list(db,category_id,offset,page_size)
    total = await news.get_news_count(db,category_id)
    hasmore = (offset+len(news_list)<total)
    return {
        "data":{
            "list":news_list,
            "total":total,
            "是否更多":hasmore
        }
    }


#获取这个列表下某个具体的新闻信息
@router.get("/detail")
async def get_news_detail(db:AsyncSession=Depends(get_db),new_id:int=Query(...,alias="id")):
    news_detail = await news.get_news_detail(db,new_id)
    await news.increase_news_view(db,new_id)
    related_news = await news.get_related_news(db,new_id,news_detail.category_id)
    return {
      "code": 200,
      "message": "success",
      "data": {
        "id": news_detail.id,
        "title": news_detail.title,
        "content": news_detail.content,
        "image": news_detail.image,
        "author": news_detail.author,
        "publishTime": news_detail.publish_time,
        "categoryId": news_detail.category_id,
        "views": news_detail.views,
        "relatedNews": related_news
      }
}
