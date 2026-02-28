# 免费 AI 服务配置指南

## 🎯 推荐方案：Ollama（完全免费，本地运行）

### 安装步骤

**1. 下载安装 Ollama**

访问 https://ollama.ai/ 下载并安装

Windows 安装完成后会自动启动服务

**2. 下载模型**

打开 PowerShell 或命令提示符：

```bash
# 下载 Llama 3.2 模型（推荐，体积适中）
ollama pull llama3.2

# 或下载其他模型
ollama pull llama3.1        # 更大更强
ollama pull qwen2.5:7b      # 中文优化
ollama pull gemma2:9b       # Google 开源模型
```

**3. 验证安装**

```bash
# 测试模型
ollama run llama3.2
>>> 你好
>>> /bye
```

**4. 配置项目**

编辑 `.env` 文件，取消注释 Ollama 配置：

```env
OLLAMA_MODEL=llama3.2
```

**5. 运行程序**

```bash
python examples\simple_example.py
```

### 优点
✅ 完全免费，无需 API 密钥
✅ 本地运行，数据隐私
✅ 无网络限制
✅ 无调用次数限制

### 缺点
❌ 需要下载模型（约 2-7GB）
❌ 需要一定的电脑配置（建议 8GB+ 内存）
❌ 首次运行较慢

---

## 🚀 备选方案1：Groq（免费在线API，速度超快）

### 配置步骤

**1. 注册账号**

访问 https://console.groq.com/ 注册免费账号

**2. 获取 API 密钥**

- 进入 API Keys 页面
- 创建新密钥
- 复制密钥

**3. 配置项目**

编辑 `.env` 文件：

```env
# 注释掉 Ollama，启用 Groq
# OLLAMA_MODEL=llama3.2

GROQ_API_KEY=gsk_xxxxxxxxxxxxx
GROQ_MODEL=llama-3.3-70b-versatile
```

**4. 运行程序**

```bash
python examples\simple_example.py
```

### 可用模型
- `llama-3.3-70b-versatile` - 推荐，性能最好
- `llama-3.1-8b-instant` - 速度最快
- `mixtral-8x7b-32768` - 长上下文

### 优点
✅ 完全免费（每分钟 30 次请求）
✅ 速度极快
✅ 无需下载模型
✅ 强大的模型性能

### 缺点
❌ 需要网络连接
❌ 有请求速率限制

---

## 🌟 备选方案2：Google Gemini（免费API）

### 配置步骤

**1. 获取 API 密钥**

访问 https://aistudio.google.com/apikey 获取免费 API 密钥

**2. 安装依赖**

```bash
python -m pip install google-generativeai
```

**3. 配置项目**

编辑 `.env` 文件：

```env
# 注释掉其他选项，启用 Gemini
# OLLAMA_MODEL=llama3.2
# GROQ_API_KEY=xxx

GOOGLE_API_KEY=AIzaSyxxxxxxxxxxxxx
GEMINI_MODEL=gemini-pro
```

### 可用模型
- `gemini-pro` - 标准模型
- `gemini-1.5-flash` - 快速模型
- `gemini-1.5-pro` - 高级模型

### 优点
✅ 完全免费
✅ Google 强大技术支持
✅ 支持多模态

### 缺点
❌ 需要网络连接
❌ 可能需要科学上网

---

## 📊 三种方案对比

| 特性 | Ollama | Groq | Google Gemini |
|------|--------|------|---------------|
| 价格 | 免费 | 免费 | 免费 |
| 速度 | 中等 | 极快 | 快 |
| 隐私 | 最好（本地） | 一般 | 一般 |
| 网络 | 不需要 | 需要 | 需要 |
| 配置 | 需要下载模型 | 简单 | 简单 |
| 限制 | 无 | 30次/分钟 | 60次/分钟 |

## 🎯 推荐选择

- **最佳方案**：Ollama（如果电脑配置足够）
- **最快方案**：Groq（如果网络好）
- **备用方案**：Google Gemini

## 🔧 快速配置命令

### 安装 Ollama（Windows）

```bash
# 1. 访问 https://ollama.ai/ 下载安装包
# 2. 双击安装
# 3. 下载模型
ollama pull llama3.2

# 4. 验证
ollama list
```

### 验证配置

```bash
# 测试模型是否可用
python -c "from dotenv import load_dotenv; import os; load_dotenv(); print('配置模型:', os.getenv('OLLAMA_MODEL') or os.getenv('GROQ_MODEL') or os.getenv('GEMINI_MODEL') or '未配置')"
```

## ❓ 常见问题

### Q: Ollama 提示连接失败？
A: 确保 Ollama 服务正在运行：
```bash
# Windows 上查看任务管理器是否有 ollama 进程
# 或重新启动 Ollama 应用
```

### Q: Groq 提示速率限制？
A: 免费版每分钟最多 30 次请求，稍等片刻再试

### Q: 需要同时配置多个吗？
A: 不需要，选择一个配置即可，程序会自动选择第一个可用的服务

## 🎉 开始使用

配置好后运行：

```bash
# 运行简单示例
python examples\simple_example.py

# 运行主程序
python main.py
```
