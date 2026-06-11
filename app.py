import streamlit as st

from parser import LearningPath
from prompt import prompt
from model import llm

from langchain_core.output_parsers import PydanticOutputParser

# OUTPUT PARSER
parser = PydanticOutputParser(
    pydantic_object=LearningPath
)

# CREATE CHAIN
chain = prompt | llm | parser

st.set_page_config(page_title="AI Learning Path Generator")

st.title("📚 AI Learning Path Generator")

skill = st.text_input("Enter Skill")

if st.button("Generate Roadmap"):

    if skill.strip() == "":
        st.warning("Please enter a skill")

    else:

        try:

            result = chain.invoke({
                "skill": skill,
                "format_instructions": parser.get_format_instructions()
            })

            st.subheader("📌 Learning Stages")

            for stage in result.learning_stages:
                st.write(f"• {stage}")

            st.subheader("📚 Key Topics")

            for topic in result.key_topics:
                st.markdown(f"### {topic.title}")
                st.write(topic.description)

            st.subheader("🎯 Summary")

            st.success(result.learning_goal_summary)

            # JSON DISPLAY
            st.subheader("📄 JSON Output")

            st.json(result.model_dump())

        except Exception as e:

            st.error("Error Occurred")
            st.write(e)