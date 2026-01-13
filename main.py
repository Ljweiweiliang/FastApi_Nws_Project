from fastapi import FastAPI
from routers import news
from fastapi.middleware.cors import CORSMiddleware


app = FastAPI()

#添加中间件 解决跨域问题
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)




#在routers中模块化路由，在main.py中挂载路由

app.include_router(news.router)


