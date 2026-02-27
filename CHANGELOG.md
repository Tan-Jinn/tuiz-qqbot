# Changelog

All notable changes to this project will be documented in this file.

## [0.2.0] - 2026-02-27

### Added

- **Chat 插件** - 智能对话功能
  - 白名单权限控制：只有在 `ALLOWED_USERS` 中的用户 AT 机器人才能触发回复
  - `/chat` 指令：与大模型对话
  - `/role` 指令：设置角色扮演模式，后续对话自动带入角色设定
  - `/model` 指令：切换使用的模型
  - 用户会话管理：保持对话上下文，支持历史消息

- **配置项**
  - `ALLOWED_USERS`: 白名单用户 QQ 号列表
  - `OPENAI_API_KEY`: OpenAI API 密钥
  - `OPENAI_BASE_URL`: OpenAI API 地址（可选）
  - `OPENAI_DEFAULT_MODEL`: 默认使用的模型

- **LLM 模块**
  - 抽象基类 `BaseLLM`，便于扩展其他模型
  - OpenAI 实现 `OpenAILLM`

### Changed

- 移除旧的 `echo` 插件
- 更新依赖：新增 `openai>=1.0.0`

### Technical

- 插件架构设计支持扩展新指令
- 会话管理支持多用户独立上下文
- 角色扮演支持自定义角色描述

## [0.1.0] - Initial Release

### Added

- NoneBot2 机器人基础框架
- NapCat 部署配置
- OneBot V11 协议适配
- Echo 回显插件
- 服务管理脚本