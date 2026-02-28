"""
高级示例：创建一个完整的内容创作团队
演示如何使用自定义代理和任务模块
"""

import os
import sys
from dotenv import load_dotenv

# 添加项目根目录到路径
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from crews.example_crew import create_content_creation_crew

# 加载环境变量
load_dotenv()


def main():
    """运行高级示例"""
    
    print("=" * 60)
    print("CrewAI 高级示例：完整的内容创作流程")
    print("=" * 60)
    
    # 获取用户输入
    topic = input("\n请输入要研究和创作的主题（直接回车使用默认主题）：").strip()
    
    if not topic:
        topic = "人工智能代理系统的发展现状"
        print(f"使用默认主题：{topic}")
    
    print(f"\n开始创作关于「{topic}」的内容...")
    print("-" * 60)
    
    # 创建内容创作团队
    crew = create_content_creation_crew(topic)
    
    try:
        # 执行任务
        result = crew.kickoff()
        
        print("\n" + "=" * 60)
        print("内容创作完成！")
        print("=" * 60)
        print("\n最终成果：")
        print("-" * 60)
        print(result)
        
        # 保存结果到文件
        output_file = "output_article.txt"
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(f"主题：{topic}\n")
            f.write("=" * 60 + "\n\n")
            f.write(str(result))
        
        print(f"\n\n结果已保存到文件：{output_file}")
        
    except Exception as e:
        print(f"\n执行过程中出现错误: {str(e)}")
        print("\n请检查：")
        print("1. .env 文件中的 OPENAI_API_KEY 是否正确")
        print("2. 网络连接是否正常")
        print("3. OpenAI API 额度是否充足")


if __name__ == "__main__":
    main()
