from ReflectionAgent import ReflectionAgent
from LLMClient import LLMClient

# Reflection (自我反思与迭代):我们构建了一个具备自我优化能力的 Reflection 智能体。通过引入“执行-反思-优化”的迭代循环，它成功地将一个效率较低的初始代码方案，优化为了一个算法上更优的高性能版本。其核心价值在于能显著提升解决方案的质量，适用于对结果的准确性和可靠性有极高要求的场景。
if __name__ == '__main__':
    try:
        llm_client = LLMClient()

        task = "编写一个Python函数，找出1到n之间所有的素数 (prime numbers)。"
        agent = ReflectionAgent(llm_client=llm_client)
        agent.run(task=task)
        
    except ValueError as e:
        print(e)
