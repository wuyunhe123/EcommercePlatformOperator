from typing import Annotated
<<<<<<< HEAD

=======
>>>>>>> 666a7c97c23f83e63fde7ca0bce8976f6355e099
from fastapi import Depends, Header
from sqlalchemy.ext.asyncio import AsyncSession

from atguigu.app.schemas import CurrentUser
from atguigu.app.services.auth import authorized_user
from atguigu.app.services.chat import ChatService
from atguigu.infrastructure.db import get_async_session

<<<<<<< HEAD
AsyncSessionDep = Annotated[AsyncSession,Depends(get_async_session)]


def required_user_role(authorization:Annotated[str | None,Header()] = None) ->CurrentUser:
    return authorized_user(authorization,"user")


UserRoleDep = Annotated[CurrentUser,Depends(required_user_role)]
=======
AsyncSessionDep = Annotated[AsyncSession, Depends(get_async_session)]


def required_user_role(authorization: Annotated[str | None, Header()] = None) -> CurrentUser:
    return authorized_user(authorization, "user")


UserRoleDep = Annotated[CurrentUser, Depends(required_user_role)]
>>>>>>> 666a7c97c23f83e63fde7ca0bce8976f6355e099


def get_chat_service(session: AsyncSessionDep) -> ChatService:
    return ChatService(session)

<<<<<<< HEAD
ChatServiceDep = Annotated[ChatService,Depends(get_chat_service)]
=======

ChatServiceDep = Annotated[ChatService, Depends(get_chat_service)]
>>>>>>> 666a7c97c23f83e63fde7ca0bce8976f6355e099
