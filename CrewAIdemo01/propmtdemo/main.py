# -*- coding: utf-8 -*-
"""
简单的 Groq API 调用示例
使用提示词调用大模型并获取结果
"""

import os
import sys
from pathlib import Path
from groq import Groq
from dotenv import load_dotenv

# 设置标准输出编码为 UTF-8，避免 Windows 控制台编码问题
if sys.platform == 'win32':
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

# 加载环境变量 - 自动查找.env文件
current_dir = Path(__file__).parent
parent_dir = current_dir.parent
env_path = parent_dir / ".env"

if env_path.exists():
    load_dotenv(dotenv_path=str(env_path))
else:
    load_dotenv()

def call_groq_api(prompt: str) -> str:
    """
    调用 Groq API
    
    Args:
        prompt: 提示词
        
    Returns:
        模型的回复
    """
    # 获取 API Key
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise ValueError("未找到 GROQ_API_KEY，请检查 .env 文件")
    
    # 获取模型名称
    model_name = os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile")
    
    # 创建 Groq 客户端
    client = Groq(api_key=api_key)
    
    # 调用 API
    try:
        chat_completion = client.chat.completions.create(
            messages=[
                {
                    "role": "user",
                    "content": prompt,
                }
            ],
            model=model_name,
            temperature=0.7,
            max_tokens=1024,
        )
        
        return chat_completion.choices[0].message.content
    except Exception as e:
        return f"调用 API 时出错: {str(e)}"


def main():
    """主函数"""
    print("=" * 60)
    print("Groq API 调用示例 - 简单提示词测试")
    print("=" * 60)
    
    # 示例提示词
    prompt = """
一个篮子有5个苹果，一共三个人分这些苹果。
第一个人拿1个。
剩下的苹果由第二个人和第三个人分。
第三个人比第二个人拿的少。
请问：第二个人拿几个？第三个人拿几个？
请详细说明计算逻辑。
"""
    
    print("\n提示词:")
    print("-" * 60)
    print(prompt)
    print("-" * 60)
    
    print("\n正在调用 Groq API...")
    
    # 调用 API 获取结果
    response = call_groq_api(prompt)
    
    print("\n大模型回复:")
    print("-" * 60)
    print(response)
    print("-" * 60)
    
    # 可以继续测试其他提示词
    print("\n" + "=" * 60)
    print("测试完成！")
    print("=" * 60)


if __name__ == "__main__":
    main()
