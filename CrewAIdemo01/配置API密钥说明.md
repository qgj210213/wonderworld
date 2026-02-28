# OpenAI API 密钥配置说明

## 问题
程序报错：`OPENAI_API_KEY is required`

## 解决方案

### 步骤1：获取 OpenAI API 密钥

1. 访问 OpenAI 官网：https://platform.openai.com/
2. 登录或注册账号
3. 进入 API Keys 页面：https://platform.openai.com/api-keys
4. 点击 "Create new secret key" 创建新密钥
5. 复制生成的密钥（注意：密钥只显示一次，请妥善保存）

### 步骤2：配置密钥

打开项目目录下的 `.env` 文件，将密钥填入：

```env
OPENAI_API_KEY=sk-proj-xxxxxxxxxxxxxxxxxxxxx
OPENAI_MODEL_NAME=gpt-4o-mini
```

**重要提示：**
- 将 `your_openai_api_key_here` 替换为你的实际 API 密钥
- API 密钥通常以 `sk-` 开头
- 不要在代码中直接写入 API 密钥
- 不要将包含真实密钥的 `.env` 文件提交到 Git

### 步骤3：验证配置

在 PowerShell 中运行以下命令验证：

```bash
python -c "from dotenv import load_dotenv; import os; load_dotenv(); print('API Key:', 'sk-...' + os.getenv('OPENAI_API_KEY', 'NOT SET')[-4:] if os.getenv('OPENAI_API_KEY') else 'NOT SET')"
```

### 步骤4：运行程序

```bash
python main.py
```

## 可选配置

### 使用国内转发服务（如果直连 OpenAI 有困难）

在 `.env` 文件中添加：

```env
OPENAI_API_BASE=https://your-proxy-service.com/v1
OPENAI_API_KEY=your_api_key_here
OPENAI_MODEL_NAME=gpt-4o-mini
```

### 使用其他模型

修改模型名称：

```env
OPENAI_MODEL_NAME=gpt-4o           # GPT-4 Turbo
OPENAI_MODEL_NAME=gpt-4o-mini      # GPT-4 Mini（推荐，性价比高）
OPENAI_MODEL_NAME=gpt-3.5-turbo    # GPT-3.5（最便宜）
```

## 费用说明

OpenAI API 是按使用量付费的：
- GPT-4o-mini: 约 $0.15 / 1M tokens（输入）
- GPT-4o: 约 $2.50 / 1M tokens（输入）
- GPT-3.5-turbo: 约 $0.50 / 1M tokens（输入）

运行一次简单示例大约消耗 5000-10000 tokens（约 $0.01-0.03）

## 常见问题

### Q1: 我没有 OpenAI 账号怎么办？
A: 需要先注册 OpenAI 账号，并添加支付方式才能使用 API。

### Q2: 提示 API 密钥无效？
A: 检查以下几点：
- 密钥是否完整复制
- 密钥前后是否有多余空格
- 密钥是否已过期或被删除
- 账户是否有可用余额

### Q3: 连接超时或网络错误？
A: 可能需要：
- 检查网络连接
- 使用代理服务
- 配置 OPENAI_API_BASE 使用转发服务

### Q4: 如何查看 API 使用情况？
A: 访问 https://platform.openai.com/usage 查看用量和费用

## 安全提醒

⚠️ **重要：**
- 不要将 `.env` 文件提交到公开的代码仓库
- 不要在代码中硬编码 API 密钥
- 定期轮换 API 密钥
- 设置使用限额防止意外消费
- 如果密钥泄露，立即在 OpenAI 平台删除并重新生成
