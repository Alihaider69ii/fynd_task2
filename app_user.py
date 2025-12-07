import streamlit as st
import pandas as pd
import json
from llm_utils import generate_ai_response

DATA_PATH = "data/reviews.csv"

st.title("⭐ User Review Submission")

rating = st.selectbox("Select Rating", [1, 2, 3, 4, 5])
review = st.text_area("Write your review")

if st.button("Submit Review"):

    ai_raw = generate_ai_response(review, rating)

    # QUOTA FALLBACK
    if ("429" in ai_raw) or ("quota" in ai_raw.lower()):
        ai_json = {
            "response": "Thank you for your feedback! Your review has been recorded.",
            "summary": f"The user submitted a {rating}-star review.",
            "action": "Monitor user sentiment."
        }
    else:
        try:
            ai_json = json.loads(ai_raw)
        except:
            ai_json = {
                "response": "Thank you for your review!",
                "summary": "A user expressed their thoughts.",
                "action": "Analyze sentiment and take action."
            }

    new_row = {
        "rating": rating,
        "review": review,
        "ai_response": ai_json.get("response", ""),
        "ai_summary": ai_json.get("summary", ""),
        "ai_action": ai_json.get("action", "")
    }

    df = pd.read_csv(DATA_PATH)
    df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)
    df.to_csv(DATA_PATH, index=False)

    st.success("Review submitted!")
    st.subheader("AI Response:")
    st.write(ai_json.get("response", ""))
