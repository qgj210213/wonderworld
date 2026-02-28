"""
CrewAI 主程序入口
演示如何创建一个简单的AI代理团队
"""

import os
from dotenv import load_dotenv
from crewai import Agent, Task, Crew, Process
from crewai import LLM

# 加载环境变量
load_dotenv()


def get_llm():
    """获取配置的LLM模型"""
    
    # 选项1: 使用 Ollama（本地免费，推荐）
    if os.getenv('OLLAMA_MODEL'):
        model_name = os.getenv('OLLAMA_MODEL')
        print(f"✓ 使用 Ollama 本地模型: {model_name}")
        return LLM(
            model=f"ollama/{model_name}",
            base_url="http://localhost:11434"
        )
    
    # 选项2: 使用 Groq（免费API）
    elif os.getenv('GROQ_API_KEY'):
        model_name = os.getenv('GROQ_MODEL', 'llama-3.3-70b-versatile')
        print(f"✓ 使用 Groq 模型: {model_name}")
        return LLM(
            model=f"groq/{model_name}",
            api_key=os.getenv('GROQ_API_KEY')
        )
    
    # 选项3: 使用 Google Gemini（免费API）
    elif os.getenv('GOOGLE_API_KEY'):
        model_name = os.getenv('GEMINI_MODEL', 'gemini-pro')
        print(f"✓ 使用 Gemini 模型: {model_name}")
        return LLM(
            model=f"gemini/{model_name}",
            api_key=os.getenv('GOOGLE_API_KEY')
        )
    
    # 选项4: 使用 OpenAI（付费）
    elif os.getenv('OPENAI_API_KEY'):
        model_name = os.getenv('OPENAI_MODEL_NAME', 'gpt-4o-mini')
        print(f"✓ 使用 OpenAI 模型: {model_name}")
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
    """主函数 - 创建并运行一个简单的AI代理团队"""
    
    print("=" * 50)
    print("CrewAI 演示程序")
    print("=" * 50)
    
    # 获取配置的LLM
    try:
        llm = get_llm()
    except ValueError as e:
        print(f"\n错误: {e}")
        return
    
    # 创建研究员代理
    researcher = Agent(
        role='研究员',
        goal='进行深入的研究并收集准确的信息',
        backstory="""你是一位经验丰富的研究员，擅长从各种来源收集和分析信息。
        你注重细节，总是确保信息的准确性和可靠性。""",
        verbose=True,
        allow_delegation=False,
        llm=llm
    )
    
    # 创建作家代理
    writer = Agent(
        role='技术作家',
        goal='将复杂的技术内容转化为易于理解的文章',
        backstory="""你是一位才华横溢的技术作家，能够将复杂的概念用简单明了的语言表达出来。
        你的文章总是结构清晰、逻辑严密。""",
        verbose=True,
        allow_delegation=False,
        llm=llm
    )
    
    # 创建研究任务
    research_task = Task(
        description="""研究人工智能在2025年的最新发展趋势。
        重点关注：
        1. 大语言模型的进展
        2. AI代理系统
        3. 多模态AI应用
        
        提供详细的研究报告，包含关键发现和数据支持。""",
        agent=researcher,
        expected_output="一份详细的研究报告，包含AI发展趋势的关键发现"
    )
    
    # 创建写作任务
    writing_task = Task(
        description="""基于研究员的报告，撰写一篇关于2025年AI发展趋势的技术文章。
        
        文章要求：
        1. 结构清晰，包含引言、主体和结论
        2. 语言通俗易懂
        3. 包含具体的例子和应用场景
        4. 字数在800-1000字左右
        
        确保文章既有深度又易于理解。""",
        agent=writer,
        expected_output="一篇结构完整、通俗易懂的AI趋势技术文章",
        context=[research_task]  # 依赖研究任务的结果
    )
    
    # 创建团队
    crew = Crew(
        agents=[researcher, writer],
        tasks=[research_task, writing_task],
        process=Process.sequential,  # 顺序执行任务
        verbose=True
    )
    
    # 执行任务
    print("\n开始执行任务...")
    print("-" * 50)
    
    try:
        result = crew.kickoff()
        
        print("\n" + "=" * 50)
        print("任务完成！")
        print("=" * 50)
        print("\n最终结果：")
        print("-" * 50)
        print(result)
        
    except Exception as e:
        print(f"\n执行过程中出现错误: {str(e)}")
        print("\n请检查：")
        print("1. 如果使用 Ollama: 确保已安装并运行 'ollama serve'")
        print("2. 如果使用在线API: 检查 API Key 是否正确")
        print("3. 网络连接是否正常")
        print("4. 模型名称是否正确")


if __name__ == "__main__":
    main()
