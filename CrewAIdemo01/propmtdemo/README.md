# Prompt Demo - 简单提示词调用示例

这是一个简单的示例项目，展示如何使用 Groq API 调用大模型来回答问题。

## 功能说明

通过提示词（Prompt）调用 Groq 提供的大模型服务，获取 AI 生成的答案。

## 示例问题

```
一个篮子有5个苹果，一共三个人分这些苹果。
第一个人拿1个。
剩下的苹果由第二个人和第三个人分。
第三个人比第二个人拿的少。
请问：第二个人拿几个？第三个人拿几个？
请详细说明计算逻辑。
```

## 安装依赖

```bash
pip install -r requirements.txt
```

## 配置

确保在上级目录的 `.env` 文件中配置了以下环境变量：

```
GROQ_API_KEY=your_groq_api_key_here
GROQ_MODEL=llama-3.3-70b-versatile
```

## 运行

```bash
python main.py
```

## 文件说明

- `main.py`: 主程序文件，包含调用 Groq API 的逻辑
- `requirements.txt`: 项目依赖
- `README.md`: 项目说明文档

## 如何修改提示词

在 `main.py` 文件中的 `main()` 函数里，找到 `prompt` 变量，修改为你想要的提示词即可。

```python
prompt = """
你的提示词内容
"""
```

## API 参数说明

- `temperature`: 控制输出的随机性，范围 0-1，值越大越随机
- `max_tokens`: 最大输出长度
- `model`: 使用的模型名称

## 注意事项

1. 确保已经注册 Groq 账号并获取了 API Key
2. API Key 不要泄露到公开仓库
3. 免费账号有调用次数限制，请合理使用
