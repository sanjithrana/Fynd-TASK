import streamlit as st
import json
from groq import Groq
from datetime import datetime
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

def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=2)

st.title("📝 Customer Feedback")

rating = st.selectbox("Select Rating", [1, 2, 3, 4, 5])
review = st.text_area("Write your review")

if st.button("Submit"):
    if review.strip():
        prompt = f"""
        Respond politely to this customer review.

        Rating: {rating}
        Review: "{review}"
        """

        response = client.chat.completions.create(
            model=MODEL,
            messages=[{"role": "user", "content": prompt}],
            temperature=0.3
        )

        ai_reply = response.choices[0].message.content.strip()

        data = load_data()
        data.append({
            "timestamp": str(datetime.now()),
            "rating": rating,
            "review": review,
            "ai_response": ai_reply
        })
        save_data(data)

        st.success("Feedback submitted!")
        st.subheader("🤖 AI Response")
        st.write(ai_reply)
    else:
        st.warning("Please write a review.")
