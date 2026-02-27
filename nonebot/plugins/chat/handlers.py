"""消息处理器模块"""

from typing import Optional, Tuple
from nonebot import on_message, logger
from nonebot.exception import FinishedException
from nonebot.adapters.onebot.v11 import MessageEvent

from .config import get_config
from .session import SessionManager
from .commands import get_command


# 会话管理器
session_manager = SessionManager()


def check_permission(user_id: str) -> bool:
    """检查用户是否在白名单中"""
    config = get_config()
    try:
        uid = int(user_id)
        return uid in config.allowed_users
    except ValueError:
        return False


def parse_command(text: str) -> Tuple[Optional[str], str]:
    """
    解析指令

    Args:
        text: 文本内容

    Returns:
        (command_name, command_content) 或 (None, text)
    """
    text = text.strip()
    if not text.startswith("/"):
        return None, text

    # 移除开头的 /
    text = text[1:]

    # 分离指令名和内容
    parts = text.split(maxsplit=1)
    if not parts:
        return None, ""

    command_name = parts[0].lower()
    command_content = parts[1] if len(parts) > 1 else ""

    return command_name, command_content


# 消息处理器
chat_handler = on_message(priority=5, block=True)


@chat_handler.handle()
async def handle_chat(event: MessageEvent):
    """处理聊天消息"""
    user_id = event.get_user_id()
    text_content = event.get_plaintext().strip()

    # 1. 检查 AT - 使用 NoneBot 内置方法
    if not event.is_tome():
        return  # 不是 AT 机器人，忽略

    logger.info(f"AT detected from user {user_id}: {text_content}")

    # 2. 权限检查
    if not check_permission(user_id):
        logger.info(f"Permission denied for user {user_id}")
        return  # 非白名单用户，不响应

    # 3. 解析指令
    command_name, command_content = parse_command(text_content)

    # 4. 处理消息
    if command_name:
        # 有指令，分发给对应处理器
        handler = get_command(command_name)
        if handler:
            logger.info(f"Command '{command_name}' from user {user_id}")
            try:
                reply = await handler(event, session_manager, command_content)
                await chat_handler.finish(reply)
            except FinishedException:
                raise  # 让 NoneBot 正常处理 finish 流程
            except Exception as e:
                logger.error(f"Command handler error: {e}")
                await chat_handler.finish(f"指令执行失败: {str(e)}")
        else:
            # 未知指令
            await chat_handler.finish(f"未知指令: /{command_name}")
    else:
        # 无指令，使用 echo 作为默认行为
        if not text_content:
            return  # 空消息，忽略

        handler = get_command("echo")
        if handler:
            logger.info(f"Default echo from user {user_id}")
            try:
                reply = await handler(event, session_manager, text_content)
                await chat_handler.finish(reply)
            except FinishedException:
                raise  # 让 NoneBot 正常处理 finish 流程
            except Exception as e:
                logger.error(f"Echo error: {e}")
                await chat_handler.finish(f"回显失败: {str(e)}")