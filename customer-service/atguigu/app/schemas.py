"""
契约的数据模型
<<<<<<< HEAD
客户端与服务器交互时需要双方都遵循的数据模型(对外)
BaseModel:
1.提供很多序列化和反序列化方法
2.在程序运行期间做校验(类型转换，如果转换通过，直接给你使用，反之抛出异常)
"""
from typing import Literal, Any
=======
客户端与服务端交互时需要双方都遵循的数据模型(对外)
BaseModel:
1. 提供很多序列化和反序列化方法
2. 在程序运行期间做校验(类型转换、如果转换通过，直接给你使用，反之抛出异常)
"""
from typing import Literal
>>>>>>> 666a7c97c23f83e63fde7ca0bce8976f6355e099

from pydantic import BaseModel


class CurrentUser(BaseModel):
    user_id: str
<<<<<<< HEAD
    role: Literal["user","staff","admin"] = "user"


class ChatMessageRequest(BaseModel):
    message_id: str #业务去重要用的消息ID，前端携带的
    type: str   #消息的类型，text 或者object
    content: dict[str, Any]
=======
    role: Literal["user", "staff", "admin"] = "user"
>>>>>>> 666a7c97c23f83e63fde7ca0bce8976f6355e099
