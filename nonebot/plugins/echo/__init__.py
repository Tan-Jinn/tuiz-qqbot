from nonebot import on_message, logger
from nonebot.adapters.onebot.v11 import MessageEvent

echo = on_message(priority=1, block=False)

@echo.handle()
async def _(event: MessageEvent):
    logger.info("echo triggered")
    await echo.finish(f"recv: {event.get_plaintext()}")
