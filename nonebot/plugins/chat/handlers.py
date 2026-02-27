"""消息处理器模块"""

import re
from typing import Optional, Tuple
from nonebot import on_message, logger
from nonebot.adapters.onebot.v11 import MessageEvent, Message, MessageSegment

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


def extract_at_and_content(event: MessageEvent) -> Tuple[bool, str]:
    """
    从消息中提取 AT 信息和文本内容

    Returns:
        (is_at_bot, text_content)
    """
    message = event.get_message()
    is_at_bot = False
    text_parts = []

    logger.info(f"[DEBUG] extract_at_and_content - message type: {type(message)}, len: {len(message)}")

    for seg in message:
        logger.info(f"[DEBUG] segment: type={seg.type}, data={seg.data}")
        if seg.type == "at":
            # 检查是否 AT 了机器人
            # qq 字段可能是 str 或 int
            qq = seg.data.get("qq")
            logger.info(f"[DEBUG] AT segment found, qq={qq}")
            if qq:
                is_at_bot = True
        elif seg.type == "text":
            text_parts.append(seg.data.get("text", ""))

    text_content = "".join(text_parts).strip()
    return is_at_bot, text_content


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
    message = event.get_message()
    
    # 调试：打印原始消息
    logger.info(f"[DEBUG] Raw message: {message}")
    logger.info(f"[DEBUG] Message segments: {[{'type': seg.type, 'data': seg.data} for seg in message]}")

    # 1. 检查 AT
    is_at_bot, text_content = extract_at_and_content(event)
    logger.info(f"[DEBUG] is_at_bot={is_at_bot}, text_content='{text_content}'")
    
    if not is_at_bot:
        logger.info(f"[DEBUG] Not AT bot, ignoring")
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
            except Exception as e:
                logger.error(f"Command handler error: {e}")
                await chat_handler.finish(f"指令执行失败: {str(e)}")
        else:
            # 未知指令
            await chat_handler.finish(f"未知指令: /{command_name}")
    else:
        # 无指令，使用默认聊天
        if not text_content:
            return  # 空消息，忽略

        # 使用 /chat 作为默认行为
        handler = get_command("chat")
        if handler:
            logger.info(f"Default chat from user {user_id}")
            try:
                reply = await handler(event, session_manager, text_content)
                await chat_handler.finish(reply)
            except Exception as e:
                logger.error(f"Chat error: {e}")
                await chat_handler.finish(f"对话失败: {str(e)}")