# CrewAI 工作环境

这是一个CrewAI项目的基础工作环境，用于构建和管理AI代理团队。

## 项目结构

```
CrewAIdemo01/
├── agents/          # 代理定义
├── tasks/           # 任务定义
├── tools/           # 自定义工具
├── crews/           # Crew配置
├── config/          # 配置文件
├── main.py          # 主入口文件
├── requirements.txt # 依赖包
├── .env.example     # 环境变量示例
└── README.md        # 项目说明
```

## 快速开始

### 1. 创建虚拟环境

```bash
python -m venv venv
```

### 2. 激活虚拟环境

Windows:
```bash
venv\Scripts\activate
```

Linux/Mac:
```bash
source venv/bin/activate
```

### 3. 安装依赖

```bash
pip install -r requirements.txt
```

### 4. 配置环境变量

复制 `.env.example` 为 `.env` 并填入你的API密钥：
```bash
copy .env.example .env
```

编辑 `.env` 文件，填入你的OpenAI API密钥。

### 5. 运行示例

```bash
python main.py
```

## 功能说明

- **agents/**: 定义不同角色的AI代理
- **tasks/**: 定义代理需要完成的任务
- **tools/**: 自定义工具供代理使用
- **crews/**: 组织代理团队协作
- **config/**: 配置文件（agents.yaml, tasks.yaml等）

## 注意事项

- 确保已安装Python 3.10或更高版本
- 需要有效的OpenAI API密钥
- 首次运行可能需要一些时间来下载模型

## 更多资源

- [CrewAI 官方文档](https://docs.crewai.com/)
- [CrewAI GitHub](https://github.com/joaomdmoura/crewAI)


## 手动安装依赖的方法：
最简单的方法（在 PowerShell 中执行）：
python -m pip install python-dotenv crewai
如果上面命令太慢或中断，可以分步安装：
# 步骤1：安装 python-dotenv
python -m pip install python-dotenv

# 步骤2：安装 crewai
python -m pip install crewai
使用国内镜像加速（推荐）：
python -m pip install -i https://pypi.tuna.tsinghua.edu.cn/simple python-dotenv crewai
安装完整依赖包：

我已经创建了详细的安装说明
python -m pip install -r requirements.txt