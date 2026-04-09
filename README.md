# Minimal Bot
    
这是一个极简的 AI Agent 学习项目，基于 [Byte of Nanobot](https://www.sineio.top/byte-of-nanobot/build/) 教程构建。项目旨在通过一步步的迭代，从零开始展示如何构建一个具备工具调用、记忆和技能加载等完整能力的 AI Agent。

## 目录结构

项目按照教程章节划分为不同的 Python 脚本，每个版本都在前一个版本的基础上增加了新功能：

- `ch01-mini-agent.py` —— 最基础的对话 Agent，演示了如何通过 OpenAI API 与大模型进行基础交互。
- `ch02-mini-agent-with-tools.py` —— 引入了工具系统（Tools/Function Calling），使 Agent 能够调用本地环境执行命令（`exec`）、读取文件（`read_file`）和写入文件（`write_file`）。
- `ch03-mini-agent-with-memory.py` —— 加入了文件系统的长期记忆和上下文管理引擎，在运行所在目录的 `workspace` 文件夹中持久化数据。
- `ch04-mini-agent-gateway.py` —— 消息总线/网关版本，进一步分离和解耦 Agent 层与接入层的逻辑。
- `ch05-skills-loader.py` —— 实现了更高阶的技能（Skills）加载器。

## 快速开始

### 1. 环境准备

项目推荐使用 Python 3.10 以上版本，并使用虚拟环境。

安装必要的依赖：

```bash
pip install openai
```

### 2. 配置环境密钥

出于安全考虑，本项目不使用硬编码密钥，也没有使用常规的系统环境变量，而是使用本地隐藏文件进行配置。

请在项目根目录手动创建以下三个文件并填入对应内容（这些文件已被加入 `.gitignore` 防止泄露）：

- **`.openai_base`**: API 基础地址 (比如 `https://openrouter.ai/api/v1` 或其他兼容 OpenAI 格式的 endpoint)
- **`.openai_key`**: 你的 API Key
- **`.openai_model`**: 你要使用的模型名称 (比如 `openrouter/free`，`gpt-4o-mini`，或 `deepseek-chat` 等)

> 注：不要在文件中留有多余的空行或换行符，首行写入值即可。

### 3. 运行项目

配置完成后，就可以通过运行各个阶段的脚本来体验：

```bash
python ch01-mini-agent.py
# 或
python ch02-mini-agent-with-tools.py
# 或
python ch03-mini-agent-with-memory.py
```

## 注意事项

- **安全性**：`ch02` 及其之后的版本具备本地 shell 执行和文件读写的权限，即使内部实现做了基础的危险命令拦截，但也请务必在安全的沙盒环境（如 Docker、虚拟机）或对本地无重要文件的测试目录下运行。
- **自动创建记忆空间**：`ch03` 及其以后的版本会自动在当前目录下创建一个 `workspace` 文件夹，包含 `memory`, `SOUL.md`, `AGENTS.md`, `USER.md` 等上下文控制文件，可以通过直接编辑这些文件来影响 Bot 的个性和行为模式。
