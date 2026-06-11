
from langchain_core.prompts import PromptTemplate

template = """
You are an expert AI Learning Path Generator.

Generate a detailed roadmap for the skill: {skill}

Return ONLY valid JSON.

Expected JSON format:

{{
  "learning_stages": [
    "Foundational Knowledge",
    "Core Concepts",
    "Intermediate Applications",
    "Advanced Concepts",
    "Specialization",
    "Industry-Level Mastery"
  ],

  "key_topics": [
    {{
      "title": "Topic Name",
      "description": "Short explanation"
    }}
  ],

  "learning_goal_summary": "Complete roadmap summary"
}}
"""

prompt = PromptTemplate(
    template=template,
    input_variables=["skill"]
)

