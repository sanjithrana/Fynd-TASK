import streamlit as st
import json
from groq import Groq

import os
client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)
MODEL = "llama-3.1-8b-instant"
DATA_FILE = "data.json"

def load_data():
    try:
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    except:
        return []

st.title("📊 Admin Dashboard")

data = load_data()

if not data:
    st.info("No submissions yet.")
else:
    for idx, item in enumerate(reversed(data), 1):
        st.subheader(f"Review #{idx}")
        st.write("⭐ Rating:", item["rating"])
        st.write("📝 Review:", item["review"])
        st.write("🤖 AI Response:", item["ai_response"])

        prompt = f"""
        Review: "{item['review']}"

        1. Provide a short summary
        2. Suggest recommended business actions
        """

        response = client.chat.completions.create(
            model=MODEL,
            messages=[{"role": "user", "content": prompt}],
            temperature=0.3
        )

        result = response.choices[0].message.content.strip()
        st.write("📌 AI Insights:")
        st.write(result)
        st.divider()
