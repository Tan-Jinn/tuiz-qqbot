"""用户会话管理"""

from typing import Dict, List, Optional
from dataclasses import dataclass, field


@dataclass
class UserSession:
    """用户会话"""
    user_id: str
    role_name: str = ""
    role_prompt: str = ""
    history: List[Dict[str, str]] = field(default_factory=list)
    max_history: int = 10

    def set_role(self, role: str) -> None:
        """设置角色"""
        self.role_name = role[:20]  # 限制角色名长度
        self.role_prompt = f"你是一个{role}，请保持角色扮演。"
        self.history.clear()  # 切换角色时清空历史

    def clear_role(self) -> None:
        """清除角色"""
        self.role_name = ""
        self.role_prompt = ""
        self.history.clear()

    def add_message(self, role: str, content: str) -> None:
        """添加消息到历史"""
        self.history.append({"role": role, "content": content})
        # 保留最近 N 条消息
        if len(self.history) > self.max_history:
            self.history = self.history[-self.max_history:]


class SessionManager:
    """会话管理器"""

    def __init__(self):
        self._sessions: Dict[str, UserSession] = {}

    def get_session(self, user_id: str) -> UserSession:
        """获取用户会话，不存在则创建"""
        if user_id not in self._sessions:
            self._sessions[user_id] = UserSession(user_id=user_id)
        return self._sessions[user_id]

    def clear_session(self, user_id: str) -> None:
        """清除用户会话"""
        if user_id in self._sessions:
            del self._sessions[user_id]