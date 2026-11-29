from tools.ToolsManager import ToolsManager
from tools.Search import search
from LLMClient import LLMClient
from ReActAgent import ReActAgent

# 我们构建了一个能与外部世界交互的 ReAct 智能体。通过“思考-行动-观察”的动态循环，它成功地利用搜索引擎回答了自身知识库无法覆盖的实时性问题。其核心优势在于环境适应性和动态纠错能力，使其成为处理探索性、需要外部工具输入的任务的首选。
def agent_test():
    # 1. 初始化大语言模型封装类
    llm_client = LLMClient()

    # 2. 初始化工具执行器
    tools_manager = ToolsManager()
    search_description = "一个网页搜索引擎。当你需要回答关于时事、事实以及在你的知识库中找不到的信息时，应使用此工具。"
    tools_manager.registerTool("Search", search_description, search)
    
    agent = ReActAgent(llm_client=llm_client, toolsManager=tools_manager)

    question = "英伟达最新的GPU型号是什么"
    agent.run(question)


def tools_test():
    # 1. 初始化工具执行器
    toolsManager = ToolsManager()
    
    # 2. 注册我们的实战搜索工具
    search_description = "一个网页搜索引擎。当你需要回答关于时事、事实以及在你的知识库中找不到的信息时，应使用此工具。"
    toolsManager.registerTool("Search", search_description, search)
    
    # 3. 打印可用的工具
    print("\n--- 可用的工具 ---")
    print(toolsManager.getAvailableTools())
    
    # 4. 智能体的Action调用，这次我们问一个实时性的问题
        
    print("\n--- 执行 Action: Search['英伟达最新的GPU型号是什么'] ---")
    tool_name = "Search"
    tool_input = "英伟达最新的GPU型号是什么"
    
    tool_function = toolsManager.getTool(tool_name)
    
    if tool_function:
        observation = tool_function(tool_input)
        print("--- 观察 (Observation) ---")
        print(observation)
    else:
        print(f"错误:未找到名为 '{tool_name}' 的工具。")

if __name__ == '__main__':
    try:
        # tools_test()
        agent_test()
        
    except ValueError as e:
        print(e)