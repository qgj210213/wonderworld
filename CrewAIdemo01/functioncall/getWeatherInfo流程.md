# getWeatherInfo.py 详细业务流程分析

## 总体架构图

```mermaid
graph TD
    A[程序入口 main] --> B[解析命令行参数 argparse]
    
    B -->|--demo| C[run_demo 演示模式]
    B -->|--query| D[query_once 单次查询模式]
    B -->|无参数| E[run_interactive 交互模式]
    
    C --> C1[预定义示例查询列表]
    C1 --> C2[循环执行示例查询]
    C2 --> F[call_groq_with_function]
    
    D --> D1[接收命令行查询内容]
    D1 --> F
    
    E --> E1[显示欢迎信息]
    E1 --> E2[用户输入循环]
    E2 --> E3{检查退出条件}
    E3 -->|quit/exit| E4[程序结束]
    E3 -->|有效输入| F
    E3 -->|空输入| E2
    
    F[call_groq_with_function 核心处理] --> F1[检查 GROQ_API_KEY]
    F1 -->|失败| F2[返回错误信息]
    F1 -->|成功| F3[创建 Groq 客户端]
    
    F3 --> F4[构建消息和工具定义]
    F4 --> F5[第一次 API 调用]
    F5 --> F6{检查 tool_calls}
    
    F6 -->|无函数调用| F7[直接返回响应]
    F6 -->|有函数调用| G[函数调用流程]
    
    G --> G1[解析函数名和参数]
    G1 --> G2[调用 get_weather 函数]
    G2 --> G3[查询天气数据库 WEATHER_DATA]
    G3 --> G4{城市存在?}
    G4 -->|是| G5[返回天气信息]
    G4 -->|否| G6[返回错误信息]
    
    G5 --> H[第二次 API 调用]
    G6 --> H
    H --> H1[发送函数结果给 Groq]
    H1 --> H2[获取最终自然语言回复]
    H2 --> I[输出结果]
    
    F7 --> I
    F2 --> I
    
    I --> J{运行模式?}
    J -->|交互模式| E2
    J -->|其他模式| K[程序结束]
    
    style A fill:#e1f5fe
    style F fill:#fff3e0
    style G fill:#f3e5f5
    style I fill:#e8f5e8
```

## 详细函数说明

### 1. 主要函数调用流程

#### main() 主函数
```python
def main():
    # 解析命令行参数
    parser = argparse.ArgumentParser()
    # 根据参数选择运行模式
    if args.demo: run_demo()
    elif args.query: query_once(args.query)
    else: run_interactive()
```

#### run_demo() 演示模式
```python
def run_demo():
    demo_queries = [
        "北京的天气怎么样？",
        "上海今天天气如何", 
        "告诉我深圳的温度"
    ]
    # 循环执行每个示例查询
    for query in demo_queries:
        response = call_groq_with_function(query)
        print(response)
```

#### run_interactive() 交互模式
```python
def run_interactive():
    while True:
        try:
            user_input = input("🔍 请输入查询 > ").strip()
            if user_input.lower() in ['quit', 'exit']: break
            response = call_groq_with_function(user_input)
            print(response)
        except EOFError:
            # 非交互环境，切换到演示模式
            run_demo()
            break
```

### 2. 核心 Function Calling 流程

#### call_groq_with_function() 核心函数
```python
def call_groq_with_function(user_input: str) -> str:
    # 1. 验证 API Key
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key: return "错误：未找到 GROQ_API_KEY"
    
    # 2. 创建客户端
    client = Groq(api_key=api_key)
    
    # 3. 第一次 API 调用 - 发送查询和函数定义
    response = client.chat.completions.create(
        model=model_name,
        messages=[{"role": "user", "content": user_input}],
        tools=[{"type": "function", "function": WEATHER_FUNCTION}],
        tool_choice="auto"
    )
    
    # 4. 检查是否需要调用函数
    if response.choices[0].message.tool_calls:
        # 5. 解析函数调用参数
        tool_call = response.choices[0].message.tool_calls[0]
        function_args = json.loads(tool_call.function.arguments)
        
        # 6. 执行本地函数
        function_response = get_weather(**function_args)
        
        # 7. 第二次 API 调用 - 发送函数结果
        final_response = client.chat.completions.create(
            model=model_name,
            messages=[
                response.choices[0].message,
                {"role": "tool", "content": json.dumps(function_response)}
            ]
        )
        return final_response.choices[0].message.content
    else:
        return response.choices[0].message.content
```

### 3. 天气函数实现

#### get_weather() 天气查询函数
```python
def get_weather(city: str) -> dict:
    if city in WEATHER_DATA:
        weather = WEATHER_DATA[city]
        return {
            "city": city,
            "temperature": weather["temperature"],
            "condition": weather["condition"], 
            "humidity": weather["humidity"],
            "status": "success"
        }
    else:
        return {
            "city": city,
            "status": "error",
            "message": f"未找到 {city} 的天气信息"
        }
```

### 4. 函数定义规范

#### WEATHER_FUNCTION 函数描述
```python
WEATHER_FUNCTION = {
    "name": "get_weather",
    "description": "获取指定城市的天气信息，包括温度、天气状况和湿度",
    "parameters": {
        "type": "object",
        "properties": {
            "city": {
                "type": "string",
                "description": "城市名称，例如：北京、上海、广州"
            }
        },
        "required": ["city"]
    }
}
```

## 数据流转说明

1. **输入阶段**：用户通过命令行参数、交互输入或演示模式提供查询
2. **预处理**：验证 API Key、构建请求消息
3. **第一次 API 调用**：发送用户查询和函数定义给 Groq
4. **函数判断**：Groq 模型判断是否需要调用本地函数
5. **函数执行**：如需调用，解析参数并执行 get_weather 函数
6. **第二次 API 调用**：将函数结果发回 Groq 获取自然语言回复
7. **结果输出**：格式化显示最终回复给用户

## 错误处理机制

- **API Key 验证**：检查环境变量中的 GROQ_API_KEY
- **网络异常**：捕获 API 调用异常并返回友好错误信息
- **输入验证**：检查用户输入是否为空或退出命令
- **环境兼容**：非交互环境自动切换到演示模式
- **城市查询**：不支持的城市返回明确错误信息

## 支持的运行模式

1. **交互模式**（默认）：持续接收用户输入直到退出
2. **演示模式**（--demo）：自动运行预设示例查询
3. **单次查询**（--query）：执行一次查询后退出

## 技术特点

- 使用 Function Calling 实现智能函数调用
- 支持多种运行模式适应不同使用场景  
- 完整的错误处理和用户友好提示
- 模拟天气数据库支持10个主要城市
- UTF-8 编码支持中文显示
