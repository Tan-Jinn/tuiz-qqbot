"""OpenAI LLM 实现"""

from typing import Optional, List, Dict
from nonebot import logger
from openai import AsyncOpenAI

from . import BaseLLM


class OpenAILLM(BaseLLM):
    """OpenAI API 实现"""

    def __init__(
        self,
        api_key: str,
        base_url: str = "https://api.openai.com/v1",
        default_model: str = "gpt-3.5-turbo",
    ):
        self._api_key = api_key
        self._base_url = base_url
        self._default_model = default_model
        self._current_model = default_model
        self._client: Optional[AsyncOpenAI] = None

    def _get_client(self) -> AsyncOpenAI:
        """获取 OpenAI 客户端"""
        if self._client is None:
            self._client = AsyncOpenAI(
                api_key=self._api_key,
                base_url=self._base_url,
            )
        return self._client

    async def chat(
        self,
        message: str,
        model: Optional[str] = None,
        system_prompt: Optional[str] = None,
        history: Optional[List[Dict[str, str]]] = None,
    ) -> str:
        """发送消息并获取回复"""
        client = self._get_client()
        use_model = model or self._current_model

        # 构建消息列表
        messages: List[Dict[str, str]] = []

        # 添加系统提示
        if system_prompt:
            messages.append({"role": "system", "content": system_prompt})

        # 添加历史消息
        if history:
            messages.extend(history)

        # 添加当前消息
        messages.append({"role": "user", "content": message})

        try:
            logger.debug(f"OpenAI request: model={use_model}, messages={len(messages)}")
            response = await client.chat.completions.create(
                model=use_model,
                messages=messages,
            )
            reply = response.choices[0].message.content or ""
            logger.debug(f"OpenAI response: {reply[:100]}...")
            return reply
        except Exception as e:
            logger.error(f"OpenAI API error: {e}")
            raise

    async def set_model(self, model: str) -> bool:
        """设置当前使用的模型"""
        self._current_model = model
        logger.info(f"Model switched to: {model}")
        return True

    def get_current_model(self) -> str:
        """获取当前使用的模型名称"""
        return self._current_model