from PlanAndSolveAgent import PlanAndSolveAgent
from LLMClient import LLMClient

# 我们实现了一个先规划后执行的 Plan-and-Solve 智能体，并利用它解决了需要多步推理的数学应用题。它将复杂的任务分解为清晰的步骤，然后逐一执行。其核心优势在于结构性和稳定性，特别适合处理逻辑路径确定、内部推理密集的任务。
if __name__ == '__main__':
    try:
        llm_client = LLMClient()

        question = "一个水果店周一卖出了15个苹果。周二卖出的苹果数量是周一的两倍。周三卖出的数量比周二少了5个。请问这三天总共卖出了多少个苹果？"
        agent = PlanAndSolveAgent(llm_client=llm_client)
        agent.run(question=question)
        
    except ValueError as e:
        print(e)