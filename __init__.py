# 太一情景模式 Agent 全域自进化智能体

> **版本**: v7.0 (全域自进化版)  
> **创建时间**: 2026-04-15  
> **作者**: 太一 AGI  
> **许可**: MIT

"""
太一情景模式 Agent 全域自进化智能体

核心能力:
1. 全网心理学学习 - 博主/博客/论文/报告
2. 知识蒸馏 - 提取心理学理论/干预方案
3. 用户状态识别 - 384 状态库动态匹配 (+8%/代)
4. 内容生成进化 - 个性化内容优化 (+10%/代)
5. 反馈学习进化 - 用户反馈→模型优化 (+12%/代)
6. 模型进化 - 状态识别模型持续优化 (+8%/代)
7. 递归优化 - 反馈收集/迭代优化/A/B 测试
"""

from .core import ScenarioAgent, LearningEngine, EvolutionEngine, ApplicationEngine, UserState

__version__ = "7.0.0"
__all__ = [
    "ScenarioAgent",
    "LearningEngine",
    "EvolutionEngine",
    "ApplicationEngine",
    "UserState"
]
