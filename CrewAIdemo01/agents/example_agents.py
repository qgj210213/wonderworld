"""
示例代理定义
定义各种AI代理的角色和能力
"""

from crewai import Agent


def create_researcher() -> Agent:
    """创建研究员代理"""
    return Agent(
        role='高级研究员',
        goal='进行全面深入的研究，提供准确可靠的信息',
        backstory="""你是一位拥有10年经验的研究专家。
        你精通信息检索、数据分析和批判性思维。
        你总是从多个角度验证信息的准确性，并提供有价值的见解。""",
        verbose=True,
        allow_delegation=False
    )


def create_writer() -> Agent:
    """创建技术作家代理"""
    return Agent(
        role='资深技术作家',
        goal='创作高质量、易于理解的技术内容',
        backstory="""你是一位经验丰富的技术作家，曾为多家知名科技媒体撰稿。
        你擅长将复杂的技术概念转化为引人入胜的故事。
        你的文章总是结构清晰、逻辑严密、语言优美。""",
        verbose=True,
        allow_delegation=False
    )


def create_analyst() -> Agent:
    """创建数据分析师代理"""
    return Agent(
        role='数据分析师',
        goal='分析数据并提供有价值的洞察',
        backstory="""你是一位数据分析专家，精通统计学和数据可视化。
        你能够从大量数据中发现模式和趋势，并提供可操作的建议。""",
        verbose=True,
        allow_delegation=False
    )


def create_reviewer() -> Agent:
    """创建审核员代理"""
    return Agent(
        role='内容审核员',
        goal='确保内容的质量和准确性',
        backstory="""你是一位严谨的内容审核专家。
        你具有敏锐的洞察力，能够发现内容中的错误、不一致和改进空间。
        你的反馈总是具体、建设性的。""",
        verbose=True,
        allow_delegation=False
    )
