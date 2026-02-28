# -*- coding: utf-8 -*-
"""
Function Calling 示例 - 天气查询
使用 Groq API 的 Function Calling 功能实现智能天气查询
"""

import os
import sys
import json
import argparse
from pathlib import Path
from groq import Groq
from dotenv import load_dotenv

# 设置标准输出编码为 UTF-8，避免 Windows 控制台编码问题
if sys.platform == 'win32':
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

# 加载环境变量
current_dir = Path(__file__).parent
parent_dir = current_dir.parent
env_path = parent_dir / ".env"

if env_path.exists():
    load_dotenv(dotenv_path=str(env_path))
else:
    load_dotenv()


# 模拟天气数据库（实际项目中应该调用真实的天气API）
WEATHER_DATA = {
    "北京": {"temperature": -2, "condition": "晴", "humidity": 45},
    "上海": {"temperature": 8, "condition": "多云", "humidity": 65},
    "广州": {"temperature": 18, "condition": "阴", "humidity": 75},
    "深圳": {"temperature": 20, "condition": "晴", "humidity": 70},
    "成都": {"temperature": 10, "condition": "阴", "humidity": 80},
    "杭州": {"temperature": 6, "condition": "小雨", "humidity": 85},
    "西安": {"temperature": 3, "condition": "多云", "humidity": 55},
    "武汉": {"temperature": 5, "condition": "阴", "humidity": 70},
    "重庆": {"temperature": 12, "condition": "雾", "humidity": 90},
    "天津": {"temperature": 0, "condition": "晴", "humidity": 50},
}


def get_weather(city: str) -> dict:
    """
    获取指定城市的天气信息
    
    Args:
        city: 城市名称
        
    Returns:
        包含天气信息的字典
    """
    # 模拟获取天气数据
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


# 定义 Function Calling 的函数描述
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


def call_groq_with_function(user_input: str) -> str:
    """
    使用 Function Calling 调用 Groq API
    
    Args:
        user_input: 用户输入的查询内容
        
    Returns:
        模型的回复
    """
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        return "错误：未找到 GROQ_API_KEY，请检查 .env 文件"
    
    model_name = os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile")
    
    try:
        client = Groq(api_key=api_key)
        
        # 第一步：发送用户查询和函数定义
        messages = [
            {"role": "user", "content": user_input}
        ]
        
        response = client.chat.completions.create(
            model=model_name,
            messages=messages,
            tools=[{"type": "function", "function": WEATHER_FUNCTION}],
            tool_choice="auto",
            temperature=0.1,
        )
        
        response_message = response.choices[0].message
        
        # 检查模型是否想调用函数
        if response_message.tool_calls:
            # 第二步：执行函数调用
            tool_call = response_message.tool_calls[0]
            function_name = tool_call.function.name
            function_args = json.loads(tool_call.function.arguments)
            
            print(f"🔧 模型决定调用函数: {function_name}")
            print(f"📝 函数参数: {json.dumps(function_args, ensure_ascii=False)}")
            
            # 调用实际函数
            if function_name == "get_weather":
                function_response = get_weather(**function_args)
                print(f"📊 函数返回结果: {json.dumps(function_response, ensure_ascii=False)}\n")
                
                # 第三步：将函数结果发送回模型
                messages.append(response_message)
                messages.append({
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "name": function_name,
                    "content": json.dumps(function_response, ensure_ascii=False)
                })
                
                # 获取最终回复
                final_response = client.chat.completions.create(
                    model=model_name,
                    messages=messages,
                    temperature=0.5,
                )
                
                return final_response.choices[0].message.content
        else:
            # 模型直接回复，不需要调用函数
            return response_message.content
            
    except Exception as e:
        return f"错误: {str(e)}"


def run_demo():
    """
    运行演示模式 - 自动查询几个示例
    """
    print("=" * 60)
    print("🌤️  Function Calling 天气查询系统 - 演示模式")
    print("=" * 60)
    print("\n使用 Groq API 的 Function Calling 功能查询天气信息")
    print(f"支持的城市: {', '.join(WEATHER_DATA.keys())}")
    print("=" * 60 + "\n")
    
    demo_queries = [
        "北京的天气怎么样？",
        "上海今天天气如何",
        "告诉我深圳的温度"
    ]
    
    for i, query in enumerate(demo_queries, 1):
        print(f"📝 示例查询 {i}: {query}")
        print("-" * 60)
        response = call_groq_with_function(query)
        print("💬 回复:")
        print(response)
        print("=" * 60 + "\n")
        
        if i < len(demo_queries):
            import time
            time.sleep(1)  # 避免 API 频率限制


def query_once(query: str):
    """
    单次查询模式 - 查询一次后退出
    """
    print("=" * 60)
    print("🌤️  Function Calling 天气查询系统")
    print("=" * 60)
    print(f"\n🔍 查询: {query}\n")
    
    response = call_groq_with_function(query)
    
    print("💬 回复:")
    print("-" * 60)
    print(response)
    print("-" * 60)


def main():
    """
    主程序 - 支持多种运行模式
    """
    # 解析命令行参数
    parser = argparse.ArgumentParser(
        description='Function Calling 天气查询系统',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog='''
使用示例:
  python getWeatherInfo.py                    # 交互模式
  python getWeatherInfo.py --demo              # 演示模式（自动运行示例）
  python getWeatherInfo.py --query "北京天气"   # 单次查询模式
  python getWeatherInfo.py -q "上海的温度"      # 单次查询（简写）
        '''
    )
    parser.add_argument('--demo', action='store_true', 
                        help='运行演示模式（自动查询示例）')
    parser.add_argument('-q', '--query', type=str, 
                        help='单次查询模式，查询指定内容后退出')
    
    args = parser.parse_args()
    
    # 根据参数选择运行模式
    if args.demo:
        # 演示模式
        run_demo()
    elif args.query:
        # 单次查询模式
        query_once(args.query)
    else:
        # 交互模式
        run_interactive()


def run_interactive():
    """
    交互模式 - 持续接收用户输入
    """
    print("=" * 60)
    print("🌤️  Function Calling 天气查询系统 - 交互模式")
    print("=" * 60)
    print("\n使用 Groq API 的 Function Calling 功能查询天气信息")
    print(f"支持的城市: {', '.join(WEATHER_DATA.keys())}")
    print("\n提示：")
    print("  - 输入城市名查询天气，例如：北京的天气")
    print("  - 输入 'quit' 或 'exit' 退出程序")
    print("\n💡 提示：如果无法输入，请使用以下方式运行：")
    print("   python getWeatherInfo.py --demo              # 演示模式")
    print("   python getWeatherInfo.py --query '北京天气'   # 单次查询")
    print("=" * 60 + "\n")
    
    while True:
        try:
            # 获取用户输入
            user_input = input("🔍 请输入查询 > ").strip()
            
            # 检查是否退出
            if user_input.lower() in ['quit', 'exit', '退出', 'q']:
                print("\n👋 再见！")
                break
            
            # 检查是否为空
            if not user_input:
                print("⚠️  请输入有效的查询内容\n")
                continue
            
            # 调用 API
            print("\n⏳ 正在查询...\n")
            response = call_groq_with_function(user_input)
            
            # 显示结果
            print("💬 回复:")
            print("-" * 60)
            print(response)
            print("-" * 60 + "\n")
            
        except EOFError:
            # 如果遇到 EOF（通常是不支持交互式输入）
            print("\n⚠️  检测到非交互式环境，自动切换到演示模式...\n")
            run_demo()
            break
        except KeyboardInterrupt:
            print("\n\n👋 程序已中断，再见！")
            break
        except Exception as e:
            print(f"\n❌ 发生错误: {str(e)}\n")
            # 如果发生其他错误，可能是环境不支持，提供帮助信息
            if "input" in str(e).lower():
                print("\n💡 看起来当前环境不支持交互式输入，请尝试：")
                print("   python getWeatherInfo.py --demo")
                break


if __name__ == "__main__":
    main()
