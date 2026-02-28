"""
简单示例：创建一个基础的AI代理团队
"""

import os
import sys
from dotenv import load_dotenv

# 添加项目根目录到路径
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from crewai import Agent, Task, Crew, Process
from crewai import LLM

# 加载环境变量
load_dotenv()

# 配置使用的模型（选择一个）
def get_llm():
    """获取配置的LLM模型"""
    
    # 选项1: 使用 Ollama（本地免费，推荐）
    if os.getenv('OLLAMA_MODEL'):
        model_name = os.getenv('OLLAMA_MODEL')
        print(f"使用 Ollama 本地模型: {model_name}")
        return LLM(
            model=f"ollama/{model_name}",
            base_url="http://localhost:11434"
        )
    
    # 选项2: 使用 Groq（免费API）
    elif os.getenv('GROQ_API_KEY'):
        model_name = os.getenv('GROQ_MODEL', 'llama-3.3-70b-versatile')
        print(f"使用 Groq 模型: {model_name}")
        return LLM(
            model=f"groq/{model_name}",
            api_key=os.getenv('GROQ_API_KEY')
        )
    
    # 选项3: 使用 Google Gemini（免费API）
    elif os.getenv('GOOGLE_API_KEY'):
        model_name = os.getenv('GEMINI_MODEL', 'gemini-pro')
        print(f"使用 Gemini 模型: {model_name}")
        return LLM(
            model=f"gemini/{model_name}",
            api_key=os.getenv('GOOGLE_API_KEY')
        )
    
    # 选项4: 使用 OpenAI（付费）
    elif os.getenv('OPENAI_API_KEY'):
        model_name = os.getenv('OPENAI_MODEL_NAME', 'gpt-4o-mini')
        print(f"使用 OpenAI 模型: {model_name}")
        return LLM(
            model=f"openai/{model_name}",
            api_key=os.getenv('OPENAI_API_KEY')
        )
    
    else:
        raise ValueError(
            "未配置任何AI服务！\n"
            "请在 .env 文件中配置以下选项之一：\n"
            "1. OLLAMA_MODEL (本地免费，推荐)\n"
            "2. GROQ_API_KEY (在线免费)\n"
            "3. GOOGLE_API_KEY (在线免费)\n"
            "4. OPENAI_API_KEY (付费)\n"
        )


def main():
    """运行简单示例"""
    
    print("=" * 60)
    print("CrewAI 简单示例：AI笑话创作团队")
    print("=" * 60)
    
    # 获取配置的LLM
    try:
        llm = get_llm()
    except ValueError as e:
        print(f"\n错误: {e}")
        return
    
    # 创建一个创意写手代理
    creative_writer = Agent(
        role='创意写手',
        goal='创作有趣的笑话',
        backstory='你是一位幽默大师，擅长创作各种风格的笑话。',
        verbose=True,
        llm=llm
    )
    
    # 创建笑话创作任务
    joke_task = Task(
        description='创作3个关于程序员的幽默笑话',
        agent=creative_writer,
        expected_output='3个有趣的程序员笑话'
    )
    
    # 创建团队
    crew = Crew(
        agents=[creative_writer],
        tasks=[joke_task],
        process=Process.sequential,
        verbose=True
    )
    
    # 执行任务
    print("\n开始创作笑话...")
    print("-" * 60)
    
    try:
        result = crew.kickoff()
        
        print("\n" + "=" * 60)
        print("创作完成！")
        print("=" * 60)
        print("\n结果：")
        print("-" * 60)
        print(result)
        
    except Exception as e:
        print(f"\n出现错误: {str(e)}")
        print("\n请检查：")
        print("1. 如果使用 Ollama: 确保已安装并运行 'ollama serve'")
        print("2. 如果使用在线API: 检查 API Key 是否正确")
        print("3. 网络连接是否正常")


if __name__ == "__main__":
    main()
