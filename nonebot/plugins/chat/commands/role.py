"""/role 指令 - 设置角色扮演"""

from nonebot.adapters.onebot.v11 import MessageEvent

from . import register_command, CommandHandler
from ..session import SessionManager


@register_command("role")
async def handle_role(event: MessageEvent, session_mgr: SessionManager, content: str) -> str:
    """
    处理 /role 指令

    用法: /role 猫娘
    用法: /role clear (清除角色)
    """
    session = session_mgr.get_session(event.get_user_id())

    content = content.strip()

    if not content:
        # 显示当前角色
        if session.role_prompt:
            return f"当前角色: {session.role_name}\n使用 /role clear 清除角色"
        return "当前未设置角色\n使用 /role <角色描述> 设置角色"

    if content.lower() == "clear":
        session.clear_role()
        return "已清除角色设定"

    # 设置新角色
    session.set_role(content)
    return f"已设置角色: {session.role_name}"