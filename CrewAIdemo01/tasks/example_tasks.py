"""
示例任务定义
定义各种任务及其要求
"""

from crewai import Task, Agent
from typing import List, Optional


def create_research_task(agent: Agent, topic: str, context: Optional[List[Task]] = None) -> Task:
    """
    创建研究任务
    
    Args:
        agent: 执行任务的代理
        topic: 研究主题
        context: 依赖的上下文任务
    
    Returns:
        Task: 配置好的研究任务
    """
    return Task(
        description=f"""对"{topic}"进行全面深入的研究。
        
        研究要求：
        1. 收集最新、最权威的信息
        2. 分析当前趋势和未来发展方向
        3. 识别关键挑战和机遇
        4. 提供数据支持和案例研究
        
        输出一份结构化的研究报告。""",
        agent=agent,
        expected_output=f"关于{topic}的详细研究报告，包含趋势分析和关键发现",
        context=context or []
    )


def create_writing_task(agent: Agent, content_type: str = "文章", context: Optional[List[Task]] = None) -> Task:
    """
    创建写作任务
    
    Args:
        agent: 执行任务的代理
        content_type: 内容类型（文章、报告、博客等）
        context: 依赖的上下文任务
    
    Returns:
        Task: 配置好的写作任务
    """
    return Task(
        description=f"""基于研究结果，撰写一篇高质量的{content_type}。
        
        写作要求：
        1. 结构清晰：包含引言、主体和结论
        2. 语言流畅：使用通俗易懂的语言
        3. 内容丰富：包含具体例子和应用场景
        4. 逻辑严密：论点清晰，论据充分
        5. 字数适中：800-1200字
        
        确保内容既有深度又具可读性。""",
        agent=agent,
        expected_output=f"一篇完整的{content_type}，结构清晰、内容丰富",
        context=context or []
    )


def create_analysis_task(agent: Agent, data_description: str, context: Optional[List[Task]] = None) -> Task:
    """
    创建数据分析任务
    
    Args:
        agent: 执行任务的代理
        data_description: 数据描述
        context: 依赖的上下文任务
    
    Returns:
        Task: 配置好的分析任务
    """
    return Task(
        description=f"""分析{data_description}并提供有价值的洞察。
        
        分析要求：
        1. 识别关键模式和趋势
        2. 进行统计分析
        3. 提供可视化建议
        4. 给出可操作的建议
        
        输出一份数据分析报告。""",
        agent=agent,
        expected_output=f"{data_description}的详细分析报告，包含关键洞察和建议",
        context=context or []
    )


def create_review_task(agent: Agent, content_type: str = "内容", context: Optional[List[Task]] = None) -> Task:
    """
    创建审核任务
    
    Args:
        agent: 执行任务的代理
        content_type: 审核的内容类型
        context: 依赖的上下文任务
    
    Returns:
        Task: 配置好的审核任务
    """
    return Task(
        description=f"""审核{content_type}并提供改进建议。
        
        审核要点：
        1. 准确性：检查事实和数据的准确性
        2. 完整性：确保内容全面完整
        3. 可读性：评估语言和结构
        4. 一致性：检查格式和风格的一致性
        
        提供具体的改进建议。""",
        agent=agent,
        expected_output=f"{content_type}的审核报告，包含问题列表和改进建议",
        context=context or []
    )
