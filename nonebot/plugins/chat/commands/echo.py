"""/echo 指令 - 回显消息"""

from nonebot.adapters.onebot.v11 import MessageEvent

from . import register_command
from ..session import SessionManager


@register_command("echo")
async def handle_echo(event: MessageEvent, session_mgr: SessionManager, content: str) -> str:
    """
    处理 /echo 指令

    用法: /echo 你好
    """
    return content if content.strip() else "请输入要回显的内容"