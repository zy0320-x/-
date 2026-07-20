<<<<<<< HEAD
# 🤖 多智能体圆桌协作系统 (Multi-Agent Roundtable Collaboration System)

## 📖 项目简介

本项目是一个基于大语言模型的多智能体协作系统，模拟企业内部的 **"圆桌会议"** 🪑 场景。多个具有不同专业角色的 AI Agent 围坐一堂，针对 **"短视频AI工具新品发布线上推广"** 🎬 这一主题，进行多轮讨论、观点碰撞、方案优化，最终达成共识 ✅ 并生成完整的推广方案报告 📄。

---

## 🏗️ 系统架构

```
┌─────────────────────────────────────────────────────────────┐
│                       🎙️ 主持人调度Agent                      │
│              负责会议流程管理、发言引导、共识判定                  │
└──────────────────────┬──────────────────────────────────────┘
                       │
        ┌──────────────┼──────────────┐
        │              │              │
        ▼              ▼              ▼
┌──────────────┐ ┌──────────┐ ┌──────────────┐
│  📢 市场Agent │ │ 💰 财务Agent│ │ ⚖️ 合规Agent  │
│ 营销策划专家   │ │ 风控专家   │ │ 合规审计专家   │
└──────────────┘ └──────────┘ └──────────────┘
```

### 🧩 核心组件

| 模块 | 文件 | 功能 |
|------|------|------|
| 🎯 **对话管理器** | `orchestrator/dialogue_manager.py` | 协调多轮对话流程，控制发言顺序和轮次 |
| 🧬 **基础Agent** | `agents/base_agent.py` | Agent 基类，封装 OpenAI API 调用和对话历史管理 |
| 📢 **市场Agent** | `agents/market_agent.py` | 提出营销方案创意，并根据反馈优化方案 |
| 💰 **财务Agent** | `agents/finance_agent.py` | 成本核算、预算控制、ROI 评估和财务风险识别 |
| ⚖️ **合规Agent** | `agents/compliance_agent.py` | 审核推广内容合规性，识别法律风险 |
| 🎙️ **主持人Agent** | `agents/host_agent.py` | 管理会议流程，引导发言，判定共识是否达成 |
| 📊 **报告生成器** | `utils/report_generator.py` | 从对话日志生成结构化的推广方案 Markdown 报告 |
| ⚙️ **配置文件** | `config/config.py` | 全局配置（API Key、模型、轮次上限等） |
| 🚀 **启动脚本** | `main.py` | 系统入口，支持模拟模式和真实 API 模式 |

---

## 🔄 工作流程

```
Round 1: 📢 市场Agent 提出方案 → 💰 财务Agent 评估预算 → ⚖️ 合规Agent 合规审查
                                      ↓
Round 2: 📢 市场Agent 优化方案 → 💰 财务Agent 重新评估 → ⚖️ 合规Agent 复核确认
                                      ↓
Round 3: 🗳️ 各Agent 最终确认 → 🤝 达成共识 → 📄 生成报告
```

### 📋 对话流程说明

1. 🎙️ **主持人开场** — 介绍会议主题和规则
2. 💬 **多轮讨论**（默认顺序：市场 → 财务 → 合规）：
   - 🗣️ 每轮每个 Agent 依次发言
   - 🔗 主持人每轮进行总结并引导下一发言人
3. 🤝 **共识判定** — 当所有 Agent 对核心内容达成一致时，主持人宣布会议结束
4. 📄 **报告生成** — 自动将对话记录整理为结构化 Markdown 报告

=======
# AgentSim — 企业级 AI Agent 仿真决策平台

![Version](https://img.shields.io/badge/version-1.0.0-blue)
![Python](https://img.shields.io/badge/python-3.12+-green)
![React](https://img.shields.io/badge/react-19.1-61dafb)
![FastAPI](https://img.shields.io/badge/fastapi-0.115-009688)
![License](https://img.shields.io/badge/license-MIT-yellow)

> Enterprise AI Agent Simulation & Decision Platform — 构建可配置的 2D 沙盘环境，让 AI Agent 自主决策、学习与进化。

---

## ✨ 核心特性

- 🗺️ **2D 沙盘环境** — 程序化生成地图，支持墙体、陷阱、钥匙、门、宝箱、NPC、机关等
- 🤖 **AI Agent 自主决策** — Goal → Planner → Executor → Memory → Reflection 完整决策链
- 🧠 **三级记忆系统** — 短期记忆（执行记录）、长期记忆（知识图谱）、向量记忆（语义检索）
- 🔧 **8 种 Agent 工具** — Observe、Move、Pick、Use、Search、Talk、Think、Finish
- 💡 **反思引擎** — 失败自动分析、循环检测、策略自适应调整
- 📊 **多方案模拟推演** — 执行前评估多种策略的成本、风险和成功率
- 📈 **完整可视化管理** — 地图实时展示、Agent 监控、任务管理、统计报表、时间轴回放
- 🐳 **Docker 一键部署** — 数据库容器化，前后端分离架构
- 🔌 **易于扩展** — 预留多 Agent 协作、RAG 检索、MCP 工具调用接口

---

## 🏗️ 技术架构

```
┌─────────────────────────────────────────────────────────┐
│                     Frontend (React 19)                   │
│  Vite + TypeScript + Ant Design 5 + Zustand              │
│  Dashboard │ Map View │ Agent Monitor │ Timeline         │
├─────────────────────────────────────────────────────────┤
│                   Backend API (FastAPI)                    │
│  REST API + WebSocket + OpenAPI Docs                     │
├──────────┬──────────┬──────────┬──────────┬─────────────┤
│ Env      │ Tool     │ Planner  │ Executor │ Memory      │
│ Engine   │ Manager  │          │          │ Manager     │
├──────────┼──────────┼──────────┼──────────┼─────────────┤
│ Reflection│Simulation│ Event    │ World    │ Statistics  │
│ Engine   │ Engine   │ Engine   │ Model    │ Engine      │
├──────────┴──────────┴──────────┴──────────┴─────────────┤
│              LangGraph Agent Orchestration                │
├─────────────────────────────────────────────────────────┤
│     PostgreSQL 16          Redis 7         Milvus (opt)   │
│     (Docker)               (Docker)        (Docker)       │
└─────────────────────────────────────────────────────────┘
```

>>>>>>> 399b52eda171f81bb5dedb1c9b120ae5c5a5abbf
---

## 🚀 快速开始

<<<<<<< HEAD
### 📋 环境要求

- 🐍 **Python 3.8+**
- 🔌 兼容 OpenAI API 的大语言模型接口（支持 OpenAI、通义千问、DeepSeek 等）

### 📦 安装步骤

```bash
# 1. 克隆项目
git clone <your-repo-url>
cd multi-agent-roundtable

# 2. 配置环境变量
cp .env.example .env
# 编辑 .env 文件，填入你的 API Key 和模型配置

# 3. 安装依赖
pip install -r requirements.txt

# 4. 运行系统
python main.py

# Windows 用户也可直接双击 start.bat 🪟
```

### 🔑 环境变量配置

编辑 `.env` 文件：

```ini
OPENAI_API_KEY=your-api-key-here
OPENAI_MODEL=gpt-4o-mini
OPENAI_API_BASE=https://api.openai.com/v1
```

系统支持任何兼容 OpenAI API 格式的模型服务，只需修改 `OPENAI_API_BASE` 和 `OPENAI_MODEL` 即可切换不同的模型供应商（如通义千问、DeepSeek、智谱等）。

### 🎮 模拟模式

系统默认使用模拟数据运行，无需配置 API Key 即可体验完整流程 🆓。如需使用真实 LLM 进行对话，请将 `main.py` 中的 `USE_SIMULATION` 设置为 `False`，并确保 `.env` 中配置了有效的 API Key。

---

## 📂 输出文件

运行完成后，系统会在 `output/` 目录下生成以下文件：

| 文件 | 说明 |
|------|------|
| 📜 `dialogue_log.json` | 完整的多轮对话日志（JSON 格式） |
| 📝 `promotion_plan.md` | 结构化的推广方案报告（Markdown 格式） |

报告包含以下章节：
1. 🗣️ **各方初始观点** — 各 Agent 首次发言的核心内容
2. ⚡ **讨论争议点** — 讨论过程中出现的分歧和风险提示
3. 🤝 **最终共识** — 各方达成一致的最终结论
4. 🔧 **实施优化建议** — 优化迭代过程中的改进点

---

## ⚙️ 自定义配置

### 🎯 修改讨论主题

编辑 `config/config.py` 中的 `TOPIC` 变量：

```python
TOPIC = "你的自定义讨论主题"
```

### 🎭 调整 Agent 角色

每个 Agent 的系统提示词存储在 `prompts/` 目录下，可直接编辑对应的 `.txt` 文件来修改角色定义和行为约束：

- 📢 `market_prompt.txt` — 市场Agent 提示词
- 💰 `finance_prompt.txt` — 财务Agent 提示词
- ⚖️ `compliance_prompt.txt` — 合规Agent 提示词
- 🎙️ `host_prompt.txt` — 主持人Agent 提示词

### 🔄 修改对话轮次

编辑 `config/config.py` 中的相关参数：

```python
MAX_ROUNDS = 20           # 最大对话轮次
MIN_ROUNDS_PER_AGENT = 3  # 每个Agent最少发言次数
MIN_TOTAL_ROUNDS = 10     # 最小总轮次（触发共识判定前）
```

---

## 🛠️ 技术栈

- 🐍 **Python 3.8+** — 核心开发语言
- 🤖 **OpenAI Python SDK** — 大语言模型 API 调用
- 🌐 **python-dotenv** — 环境变量管理
- 📄 **PyYAML** — YAML 配置文件支持
=======
### 前置要求

- Python 3.12+
- Node.js 22+
- Docker 27+ & Docker Compose v2
- PyCharm 2024.3+（推荐）

### 1. 启动数据库

```bash
docker compose up -d
```

### 2. 启动后端

```bash
cd backend
pip install -r requirements.txt
cp .env.example .env    # 编辑填入 API Key
python -m app.main
```

后端: `http://localhost:8000` | API 文档: `http://localhost:8000/api/docs`

### 3. 启动前端

```bash
cd frontend
npm install --legacy-peer-deps
npm run dev
```

前端: `http://localhost:5173`

---

## 📖 文档

- [**第三方依赖文档**](docs/DEPENDENCIES.md) — 完整依赖清单与版本说明
- [**使用说明文档**](docs/USAGE.md) — 详细部署、配置与开发指南
- [**Demo 演示指南**](docs/DEMO_GUIDE.md) — 手把手演示教程
- [**API 文档**](http://localhost:8000/api/docs) — 后端启动后自动生成
>>>>>>> 399b52eda171f81bb5dedb1c9b120ae5c5a5abbf

---

## 📁 项目结构

```
<<<<<<< HEAD
D:\YOUYOU\
├── 🚀 main.py                      # 系统入口
├── 🪟 start.bat                    # Windows 启动脚本
├── 📦 requirements.txt             # Python 依赖
├── 🔒 .env                         # 环境变量配置（需自行创建）
├── 📋 .env.example                 # 环境变量模板
├── config/
│   ├── __init__.py
│   └── ⚙️ config.py                # 全局配置
├── agents/
│   ├── __init__.py
│   ├── 🧬 base_agent.py            # Agent 基类
│   ├── 📢 market_agent.py          # 市场Agent
│   ├── 💰 finance_agent.py         # 财务Agent
│   ├── ⚖️ compliance_agent.py      # 合规Agent
│   └── 🎙️ host_agent.py            # 主持人Agent
├── orchestrator/
│   ├── __init__.py
│   └── 🎯 dialogue_manager.py      # 对话管理器
├── prompts/
│   ├── 📢 market_prompt.txt        # 市场角色提示词
│   ├── 💰 finance_prompt.txt       # 财务角色提示词
│   ├── ⚖️ compliance_prompt.txt    # 合规角色提示词
│   └── 🎙️ host_prompt.txt          # 主持人角色提示词
├── utils/
│   ├── __init__.py
│   └── 📊 report_generator.py      # 报告生成器
└── output/
    ├── 📜 dialogue_log.json        # 对话日志输出
    └── 📝 promotion_plan.md        # 推广方案报告输出
=======
AgentSim/
├── backend/                 # FastAPI 后端
│   ├── app/
│   │   ├── api/            # REST API + WebSocket
│   │   ├── core/           # 配置、安全、日志
│   │   ├── db/             # 数据库会话
│   │   ├── models/         # ORM 模型 (7 个实体)
│   │   ├── schemas/        # Pydantic 数据验证
│   │   ├── services/       # 8 个业务引擎
│   │   └── main.py         # 应用入口
│   ├── requirements.txt
│   └── Dockerfile
├── frontend/                # React + TypeScript 前端
│   ├── src/
│   │   ├── components/     # UI 组件
│   │   ├── pages/          # 8 个功能页面
│   │   ├── services/       # API 客户端
│   │   ├── hooks/          # 自定义 Hooks
│   │   └── types/          # TypeScript 类型
│   ├── package.json
│   └── Dockerfile
├── docker/                  # Docker 编排
│   ├── docker-compose.yml  # PostgreSQL + Redis
│   └── init.sql            # 数据库初始化
├── docs/                    # 项目文档
│   ├── DEPENDENCIES.md     # 第三方依赖文档
│   └── USAGE.md            # 使用说明文档
└── README.md
>>>>>>> 399b52eda171f81bb5dedb1c9b120ae5c5a5abbf
```

---

<<<<<<< HEAD
## 🧪 扩展指南

### ➕ 添加新的 Agent 角色

1. 📝 在 `prompts/` 下创建新的提示词文件（如 `tech_prompt.txt`）
2. 🧬 在 `agents/` 下创建新的 Agent 类（如 `tech_agent.py`），继承 `BaseAgent`
3. ⚙️ 在 `config/config.py` 的 `AGENTS` 和 `SPEAKING_ORDER` 中添加新角色
4. 🔗 在 `dialogue_manager.py` 中引入并实例化新 Agent，配置其发言逻辑

### 🔀 切换模型供应商

仅需修改 `.env` 中的 `OPENAI_API_BASE` 和 `OPENAI_MODEL` 即可切换至不同的模型服务商，无需修改代码 🎉。

---

## 💡 应用场景

- 🏢 **企业营销方案策划** — 多角色头脑风暴，自动生成可落地方案
- 🛡️ **风险评估与合规审查** — 模拟财务和法务视角，提前发现潜在风险
- 🔬 **AI 协作模式研究** — 探索多智能体协作的对话流程和共识机制
- 📄 **自动化报告生成** — 会议讨论自动沉淀为结构化文档

---

## 📜 许可

本项目仅供学习和研究使用 📚。
=======
## 🎯 核心设计

### 决策流程

```
用户目标 → Planner(任务分解) → Simulation(多方案推演)
    → Executor(逐步执行) → Memory(记录)
    → Reflection(失败分析) → 策略调整 → 重新执行
```

### 引擎架构

| 引擎 | 职责 |
|------|------|
| **Environment Engine** | 2D 沙盘世界维护、碰撞检测、交互处理 |
| **World Model** | 统一世界状态容器 |
| **Tool Manager** | 8 种 Agent 工具定义与执行 |
| **Planner** | 目标分解为可执行步骤 |
| **Executor** | 逐步执行计划 |
| **Memory Manager** | 三级记忆系统管理 |
| **Reflection Engine** | 失败分析与策略改进 |
| **Simulation Engine** | 多方案预执行评估 |
| **Event Engine** | 事件总线、时间轴、统计 |

---

## 🔧 配置

主要配置在 `backend/.env`：

```env
# LLM 配置
LLM_API_KEY=your-dashscope-api-key
LLM_MODEL=qwen-turbo

# Agent 配置
AGENT_MAX_STEPS=100
AGENT_REFLECTION_THRESHOLD=3
AGENT_MEMORY_WINDOW=20

# 数据库
DB_HOST=localhost
DB_PORT=5432
```

---

## 📄 License

MIT License — 参见项目根目录

---

**Built with ❤️ using FastAPI + React + LangGraph + Docker**
>>>>>>> 399b52eda171f81bb5dedb1c9b120ae5c5a5abbf
