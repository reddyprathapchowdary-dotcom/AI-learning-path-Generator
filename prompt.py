from langchain_core.prompts import PromptTemplate

template = """
You are an expert AI Learning Roadmap Generator.

Generate a structured learning roadmap for the skill: {skill}

Rules:
1. Create logical learning stages
2. Mention important topics
3. Each topic should include:
   - title
   - description
4. Keep roadmap realistic and structured
5. Return ONLY valid JSON
6. No markdown
7. No extra explanation

{format_instructions}
"""

prompt = PromptTemplate(
    input_variables=["skill"],
    template=template
)