# Function Calling 天气查询系统

这是一个使用 Groq API 的 Function Calling 功能实现的智能天气查询系统示例。

## 功能特点

- ✅ 使用 Groq API 的 Function Calling 功能
- ✅ 命令行交互式界面
- ✅ 智能理解自然语言查询
- ✅ 自动调用天气查询函数
- ✅ 支持多个城市的天气查询
- ✅ 完美支持中文显示（Windows）

## 项目结构

```
functioncall/
├── getWeatherInfo.py    # 主程序文件
├── requirements.txt     # 依赖包列表
└── README.md           # 说明文档
```

## 安装依赖

在 functioncall 目录下运行：

```bash
pip install -r requirements.txt
```

或者使用：

```bash
pip install groq python-dotenv
```

## 配置说明

确保在 CrewAIdemo01 根目录下的 `.env` 文件中配置了 Groq API Key：

```env
GROQ_API_KEY=your_groq_api_key_here
GROQ_MODEL=llama-3.3-70b-versatile
```

如果还没有 API Key，请访问 [Groq Console](https://console.groq.com/keys) 免费获取。

## 运行程序

```bash
python getWeatherInfo.py
```

## 使用示例

启动程序后，可以输入如下查询：

```
🔍 请输入查询 > 北京的天气怎么样

🔍 请输入查询 > 上海今天天气如何

🔍 请输入查询 > 告诉我深圳的温度

🔍 请输入查询 > 广州
```

## 支持的城市

目前支持以下城市的天气查询：
- 北京、上海、广州、深圳
- 成都、杭州、西安、武汉
- 重庆、天津

## Function Calling 工作原理

1. **用户输入**：用户以自然语言输入查询（例如："北京的天气"）
2. **模型分析**：Groq 模型分析用户意图，决定是否需要调用函数
3. **函数调用**：如果需要，模型会返回函数名和参数
4. **执行函数**：程序执行实际的天气查询函数
5. **返回结果**：将函数结果发送回模型
6. **生成回复**：模型基于函数结果生成自然语言回复

## 技术栈

- **Groq API**：提供快速的 LLM 推理服务
- **Function Calling**：实现智能函数调用
- **Python 3.x**：主要编程语言
- **python-dotenv**：环境变量管理

## 扩展建议

1. **接入真实天气 API**：
   - 使用 OpenWeatherMap API
   - 使用和风天气 API
   - 使用高德天气 API

2. **添加更多功能**：
   - 天气预报（未来几天）
   - 空气质量查询
   - 生活指数（穿衣、运动等）

3. **支持更多城市**：
   - 扩展城市数据库
   - 支持国际城市查询

4. **改进用户体验**：
   - 添加图形界面
   - 支持语音输入
   - 数据可视化展示

## 注意事项

⚠️ **重要提示**：

1. 请勿将 `.env` 文件上传到公开仓库
2. 当前使用模拟数据，实际项目应接入真实天气 API
3. Function Calling 会消耗更多 API 调用次数（通常需要 2 次调用）
4. Groq 免费账户有 API 调用频率限制

## 退出程序

输入以下任意命令退出：
- `quit`
- `exit`
- `退出`
- `q`

或按 `Ctrl+C` 强制退出

## 问题排查

### 无法找到 groq 模块

```bash
pip install groq
```

### 中文乱码问题

程序已经自动处理 Windows 控制台编码问题，如果仍有问题：
- 确保文件编码为 UTF-8
- 尝试在 PowerShell 中运行（而不是 cmd）

### API 调用失败

- 检查 `.env` 文件中的 GROQ_API_KEY 是否正确
- 确认网络连接正常
- 检查是否超过 API 调用频率限制

## 许可证

本示例代码仅供学习和参考使用。
