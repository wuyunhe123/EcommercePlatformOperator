<<<<<<< HEAD
import asyncio
import selectors
=======
import  asyncio,selectors
>>>>>>> 666a7c97c23f83e63fde7ca0bce8976f6355e099
from typing import Coroutine


def run_async(coro:Coroutine):
<<<<<<< HEAD
    asyncio.run(coro,loop_factory=lambda:asyncio.SelectorEventLoop(selectors.SelectSelector()))
=======
    asyncio.run(coro, loop_factory=lambda: asyncio.SelectorEventLoop(selectors.SelectSelector()))



>>>>>>> 666a7c97c23f83e63fde7ca0bce8976f6355e099
