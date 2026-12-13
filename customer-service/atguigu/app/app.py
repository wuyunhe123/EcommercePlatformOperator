"""
创建和管理FastApi实例对象
"""

from fastapi import FastAPI
<<<<<<< HEAD
from fastapi.middleware.cors import CORSMiddleware

from atguigu.app.routers import hello, chat
from atguigu.common.settings import get_settings

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=get_settings().cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(hello.router)
app.include_router(chat.router)
=======
from  atguigu.app.routers import  hello




app = FastAPI()
app.include_router(hello.router)
>>>>>>> 666a7c97c23f83e63fde7ca0bce8976f6355e099
