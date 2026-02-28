"""
示例团队配置
创建不同类型的AI代理团队
"""

from crewai import Crew, Process
from agents.example_agents import create_researcher, create_writer, create_reviewer
from tasks.example_tasks import create_research_task, create_writing_task, create_review_task


def create_content_creation_crew(topic: str) -> Crew:
    """
    创建内容创作团队
    包括研究员、作家和审核员，协作完成高质量内容的创作
    
    Args:
        topic: 内容主题
        
    Returns:
        Crew: 配置好的团队
    """
    # 创建代理
    researcher = create_researcher()
    writer = create_writer()
    reviewer = create_reviewer()
    
    # 创建任务
    research_task = create_research_task(researcher, topic)
    writing_task = create_writing_task(writer, "技术文章", context=[research_task])
    review_task = create_review_task(reviewer, "文章", context=[writing_task])
    
    # 创建团队
    crew = Crew(
        agents=[researcher, writer, reviewer],
        tasks=[research_task, writing_task, review_task],
        process=Process.sequential,  # 顺序执行
        verbose=True
    )
    
    return crew


def create_research_crew(topic: str) -> Crew:
    """
    创建研究团队
    专注于深度研究和分析
    
    Args:
        topic: 研究主题
        
    Returns:
        Crew: 配置好的研究团队
    """
    # 创建代理
    researcher = create_researcher()
    
    # 创建任务
    research_task = create_research_task(researcher, topic)
    
    # 创建团队
    crew = Crew(
        agents=[researcher],
        tasks=[research_task],
        process=Process.sequential,
        verbose=True
    )
    
    return crew


def create_writing_crew(topic: str, research_data: str = None) -> Crew:
    """
    创建写作团队
    专注于内容创作和审核
    
    Args:
        topic: 写作主题
        research_data: 研究数据（可选）
        
    Returns:
        Crew: 配置好的写作团队
    """
    # 创建代理
    writer = create_writer()
    reviewer = create_reviewer()
    
    # 创建任务
    writing_task = create_writing_task(writer, "技术文章")
    review_task = create_review_task(reviewer, "文章", context=[writing_task])
    
    # 创建团队
    crew = Crew(
        agents=[writer, reviewer],
        tasks=[writing_task, review_task],
        process=Process.sequential,
        verbose=True
    )
    
    return crew
