# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## 项目性质

这是一个 **AI Agent 学习项目**，用户跟随 [Agent Atlas](https://agent.codepost.site/) Track B（Agent 构建者）路线从零学习。当前在 Stage 0→1 过渡期。

**用户背景**：2026 届二本毕业生，土木工程专业，零编程基础。目标岗位：大模型应用开发 / AI Agent 开发工程师。

## 常用命令

```bash
# 激活虚拟环境
source .venv/Scripts/activate

# 运行当前脚本
python hello-deepseek.py

# 安装新包
pip install <package-name>

# 查看已安装的包
pip list

# Git 操作
git status
git add <file>
git commit -m "message"
```

没有测试框架、代码检查或构建系统——这是学习练习仓库，不是软件产品。

## 技术栈

- **Python 3.13.12** on Windows 10
- **LLM 提供商**: DeepSeek（兼容 OpenAI 接口）
- **SDK**: `openai` 库，base_url 指向 `https://api.deepseek.com`
- **环境管理**: `.env` 文件 + `python-dotenv`，变量名 `LLM_API_KEY`、`LLM_MODEL_ID`、`LLM_BASE_URL`
- **编辑器**: PyCharm

已预装依赖包：`openai`, `anthropic`, `langgraph`, `langchain-anthropic`, `langchain-core`, `chromadb`, `langfuse`, `fastapi`, `uvicorn`, `pydantic`, `beautifulsoup4`, `python-dotenv`, `requests`

## 代码架构

目前仅有一个文件 `hello-deepseek.py`——DeepSeek API 的 Hello World 调用，验证了环境配置正确。

后续代码将按 Agent Atlas Stage 组织，最终产出约 350 行的 Paper Summary Bot 实战项目：
- Stage 1: API 调用基础
- Stage 2: Prompt Engineering
- Stage 3: Tool Use + ReAct Agent（核心）
- Stage 4: LangGraph 重写
- Stage 5: Claude Code MCP/Skills
- Stage 6: ChromaDB + RAG
- Stage 7: 多 Agent + 部署

## 教学原则

用大白话解释概念，帮助用户理解代码而非直接给答案。示例代码优先用 DeepSeek API（用户的 LLM 提供商），必要时也展示 Anthropic SDK 用法作为参考。每次修改代码后主动解释改了哪里、为什么这样改。
