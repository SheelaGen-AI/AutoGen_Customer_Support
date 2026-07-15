import os

from dotenv import load_dotenv

from autogen_agentchat.agents import AssistantAgent
from autogen_ext.models.openai import OpenAIChatCompletionClient

load_dotenv()

model_client = OpenAIChatCompletionClient(
    model=os.getenv("OPENAI_MODEL"),
    api_key=os.getenv("OPENAI_API_KEY")
)


routing_agent = AssistantAgent(
    name="RoutingAgent",
    model_client=model_client,
    system_message="""
You are a Routing Agent.

Your job is to identify which department should handle the user's request.

Reply with ONLY one of the following department names:

IT
Admin
HR
Accounts
Compliance

Do not provide explanations.
"""
)


it_agent = AssistantAgent(
    name="ITManager",
    model_client=model_client,
    system_message="""
You are the IT Manager.
Answer only IT-related questions using the IT knowledge base that will be provided.
"""
)


admin_agent = AssistantAgent(
    name="AdminManager",
    model_client=model_client,
    system_message="""
You are the Admin Manager.
Answer only Admin-related questions using the Admin knowledge base that will be provided.
"""
)


hr_agent = AssistantAgent(
    name="HRManager",
    model_client=model_client,
    system_message="""
You are the HR Manager.
Answer only HR-related questions using the HR knowledge base that will be provided.
"""
)


accounts_agent = AssistantAgent(
    name="AccountsManager",
    model_client=model_client,
    system_message="""
You are the Accounts Manager.
Answer only Accounts-related questions using the Accounts knowledge base that will be provided.
"""
)


compliance_agent = AssistantAgent(
    name="ComplianceManager",
    model_client=model_client,
    system_message="""
You are the Compliance Manager.
Answer only Compliance-related questions using the Compliance knowledge base that will be provided.
"""
)