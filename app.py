
import os
import streamlit as st
import json

from langchain_groq import ChatGroq
from Prompt import prompt
from parser import LearningPath

# API Key
api_key = os.getenv("GROQ_API_KEY")

# LLM
llm = ChatGroq(
    api_key=api_key,
    model_name="llama-3.3-70b-versatile"
)

# Chain
chain = prompt | llm

# Streamlit UI
st.set_page_config(page_title="AI Learning Path Generator")

st.title("📚 AI Learning Path Generator")

skill = st.text_input("Enter Skill")

if st.button("Generate"):

    with st.spinner("Generating Learning Path..."):

        response = chain.invoke({
            "skill": skill
        })

        raw_output = response.content

        try:
            data = json.loads(raw_output)

            result = LearningPath(**data)

            # Learning Stages
            st.subheader("📌 Learning Stages")

            for stage in result.learning_stages:
                st.write(f"• {stage}")

            # Key Topics
            st.subheader("📚 Key Topics")

            for topic in result.key_topics:
                st.markdown(f"### {topic.title}")
                st.write(topic.description)

            # Summary
            st.subheader("🎯 Summary")
            st.write(result.learning_goal_summary)

            # JSON Output
            st.subheader("📄 JSON Output")
            st.json(data)

        except Exception as e:
            st.error(f"Error: {e}")
            st.write(raw_output)

