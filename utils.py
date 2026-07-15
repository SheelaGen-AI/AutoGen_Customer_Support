import json
import os

from agents import (
    routing_agent,
    it_agent,
    admin_agent,
    hr_agent,
    accounts_agent,
    compliance_agent,
)

KNOWLEDGE_FOLDER = "knowledge"


def load_knowledge(department):
    file_path = os.path.join(KNOWLEDGE_FOLDER, f"{department}.json")

    if not os.path.exists(file_path):
        return {}

    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


async def detect_department(question):
    result = await routing_agent.run(task=question)
    return result.messages[-1].content.strip()


async def get_department_response(department, question):
    department = department.upper()

    agent_map = {
        "IT": ("it", it_agent),
        "ADMIN": ("admin", admin_agent),
        "HR": ("hr", hr_agent),
        "ACCOUNTS": ("accounts", accounts_agent),
        "COMPLIANCE": ("compliance", compliance_agent),
    }

    if department not in agent_map:
        return "Unknown Department", "Sorry, I could not identify the correct department."

    folder_name, agent = agent_map[department]

    knowledge = load_knowledge(folder_name)

    knowledge_text = "\n".join(
        [f"Q: {q}\nA: {a}" for q, a in knowledge.items()]
    )

    prompt = f"""
Department Knowledge Base

{knowledge_text}

User Question:
{question}

Answer only from the knowledge base.
If the answer is not available, reply exactly:

I couldn't find this information in the department knowledge base.
"""

    result = await agent.run(task=prompt)

    return agent.name, result.messages[-1].content