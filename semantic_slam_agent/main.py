
from agents import *

def run(goal):
    print("启动语义SLAM自动研究任务")
    plan = planner_agent(goal)
    research = research_agent(plan)
    code = engineer_agent(research)
    exp = experiment_agent(code)
    analysis = analyst_agent("模拟结果: mIoU 提升6%")
    report = writer_agent()

    with open("report.txt","w") as f:
        f.write(report)

    print("任务完成，报告已生成")

if __name__ == "__main__":
    run("构建多传感器融合语义SLAM系统")
