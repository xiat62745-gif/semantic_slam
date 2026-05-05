
from llm import call_llm
from memory import memory

def planner_agent(goal):
    prompt = f"""
你是语义SLAM研究规划Agent。
研究目标: {goal}
拆分详细研究步骤：数据集、算法、实验设计。
"""
    out = call_llm(prompt)
    memory.add("planner", out)
    return out

def research_agent(plan):
    prompt = f"""
你是语义SLAM文献调研Agent。
根据计划总结关键技术路线：
{plan}
"""
    out = call_llm(prompt)
    memory.add("research", out)
    return out

def engineer_agent(research):
    prompt = f"""
你是SLAM工程师。
生成PyTorch伪代码实现语义SLAM核心模块：
{research}
"""
    out = call_llm(prompt)
    memory.add("engineer", out)
    return out

def experiment_agent(code):
    prompt = f"""
根据以下算法生成实验方案与指标：
{code}
"""
    out = call_llm(prompt)
    memory.add("experiment", out)
    return out

def analyst_agent(result):
    prompt = f"""
分析语义SLAM实验结果并提出优化：
{result}
"""
    out = call_llm(prompt)
    memory.add("analysis", out)
    return out

def writer_agent():
    ctx = memory.context()
    prompt = f"""
根据完整研究过程生成论文级技术报告：
{ctx}
"""
    return call_llm(prompt)
