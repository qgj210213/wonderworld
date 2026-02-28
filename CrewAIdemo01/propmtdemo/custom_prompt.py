# -*- coding: utf-8 -*-
"""
自定义提示词示例
可以修改这个文件来测试不同的提示词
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
# 获取当前文件所在目录的父目录
current_dir = Path(__file__).parent
parent_dir = current_dir.parent
env_path = parent_dir / ".env"

# 尝试加载.env文件
if env_path.exists():
    load_dotenv(dotenv_path=str(env_path))
else:
    # 如果没找到，尝试从当前目录或更上级目录查找
    load_dotenv()


def ask_question(question: str):
    """
    向 Groq API 提问
    
    Args:
        question: 要问的问题
    """
    api_key = os.getenv("GROQ_API_KEY")
    model_name = os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile")
    
    if not api_key:
        print("错误：未找到 GROQ_API_KEY")
        return
    
    client = Groq(api_key=api_key)
    
    print(f"\n问题: {question}")
    print("-" * 60)
    
    try:
        response = client.chat.completions.create(
            messages=[{"role": "user", "content": question}],
            model=model_name,
            temperature=0.7,
            max_tokens=1024,
        )
        
        answer = response.choices[0].message.content
        print(f"回答:\n{answer}")
        print("-" * 60)
        
    except Exception as e:
        print(f"错误: {str(e)}")


if __name__ == "__main__":
    print("=" * 60)
    print("自定义提示词测试")
    print("=" * 60)
    
    # 示例 1: 数学逻辑问题
    ask_question("""
一个篮子有5个苹果，一共三个人分这些苹果。
第一个人拿1个。
剩下的苹果由第二个人和第三个人分。
第三个人比第二个人拿的少。
请问：第二个人拿几个？第三个人拿几个？
请详细说明计算逻辑和所有可能的答案。
""")
    
    # 示例 2: 你可以添加更多问题
    # ask_question("什么是人工智能？")
    
    # 示例 3: 代码生成
    # ask_question("用 Python 写一个快速排序算法")
    
    print("\n" + "=" * 60)
    print("测试完成！")
