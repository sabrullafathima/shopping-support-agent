from dotenv import load_dotenv
from langchain_openai import ChatOpenAI 
from langchain_core.tools import tool
from openai import OpenAI
import db_service
import os


# ==================================
# LOAD ENVIRONMENT VARIABLES
# ==================================

load_dotenv()
api_key = os.getenv("GROQ_API_KEY")
base_url = os.getenv("LLM_BASE_URL") 
model_name = os.getenv("LLM_MODEL")

print('URL:', base_url, '| MODEL:', model_name, '| KEY SET:', bool(api_key))
c = OpenAI(api_key=api_key, base_url=base_url)
try:
    r = c.chat.completions.create(model=model_name, messages=[{'role':'user','content':'Say hi'}])
    print(r.choices[0].message.content)
except Exception as e:
    print('ERROR:', getattr(e, 'body', e))


# ==================================
# TOOLS
# ==================================

@tool
def get_order(order_id:str):
    """Get the current status of an ecommerce order. Order IDs look like ORD-1001."""
    return db_service.get_order(order_id)

@tool
def cancel_order(order_id:str):
    """Cancel an ecommerce order. Order IDs look like ORD-1001."""
    return db_service.cancel_order(order_id)

# ==================================
# TOOL REGITERY
# ==================================

TOOLS = {
    get_order.name: get_order,
    cancel_order.name: cancel_order
}

# ==================================
# CREATE LLM
# ==================================

llm = ChatOpenAI(
    model= model_name,
    base_url= base_url,
    api_key= api_key,
    use_responses_api= False
)

# ==================================
# BIND TOOLS TO THE LLM
# ==================================

llm_with_tools = llm.bind_tools(
    list(TOOLS.values())
)

# ==================================
# CUSTOMER SUPPORT
# ==================================

def custom_support(question):

    # step 1: ask llm
    response= llm_with_tools.invoke(question)

    print("RESPONSE: ", response)

    # No Required Tool
    if not response.tool_calls:
        return response

    # Execute Tool
    tool_results= []

    for tool_call in response.tool_calls:
        tool_name= tool_call["name"]
        tool_args= tool_call["args"]

        selected_tool= TOOLS.get(tool_name)

        if selected_tool is None:
            return f"UnKnown Tool: {tool_name}" 
        
        result= selected_tool.invoke(tool_args)
        tool_results.append(
            f"Tool: {tool_name}"
            f"Results: {result}"            
            )
        
# Invoke llm with tool result
    
    final_promt = f"""
                Customer Question:
                {question}

                Tool Results:
                {chr(10).join(tool_results)}

                Answer the customer clearly and simply.

                Rules:
                - Do not show JSON.
                - Do not show tool calls.
                - Do not mention internal implementation.
                """

    final_response = llm.invoke(final_promt)
    return final_response
