import streamlit as st
import requests

st.set_page_config(page_title="DeepSeek R1 - Life Planner", layout="centered")

# ------------------------------
# UI HEADER
# ------------------------------
st.title("🧠 DeepSeek R1 — Life Planner & Decision Assistant")
st.write("Generate structured life plans powered by the DeepSeek R1 model running on Groq.")

# ------------------------------
# BACKEND URL
# ------------------------------
BACKEND_URL = "http://127.0.0.1:8000/plan"

# ------------------------------
# USER INPUTS
# ------------------------------
task = st.text_area(
    "🔍 What do you want to plan?",
    placeholder="Example: Create a 3-month roadmap to learn Python and get a tech job."
)

deadline = st.text_input(
    "📅 Deadline (optional)",
    placeholder="Example: 3 months"
)

reasoning = st.toggle(" Show reasoning (Chain of Thought)", value=False)

# ------------------------------
# GENERATE PLAN BUTTON
# ------------------------------
if st.button("Generate Plan"):
    if not task.strip():
        st.warning("Please enter a task to plan.")
    else:
        with st.spinner("Thinking with DeepSeek R1 (via Groq)..."):
            
            payload = {
                "task": task,
                "deadline": deadline if deadline else None,
                "reasoning": reasoning
            }

            try:
                response = requests.post(BACKEND_URL, json=payload)
                data = response.json()

                # --------------------------
                # SUCCESSFUL BACKEND RESPONSE
                # --------------------------
                if "plan" in data:
                    st.success("Here is your personalized plan:")

                    plan = data["plan"]

                    # Backend sends: {"plan": {"response": "text"}}
                    if isinstance(plan, dict) and "response" in plan:
                        st.write(plan["response"])
                    else:
                        st.write(plan)

                # --------------------------
                # UNEXPECTED FORMAT
                # --------------------------
                else:
                    st.error("Unexpected response from backend:")
                    st.write(data)

            except Exception as e:
                st.error(" Error connecting to backend:")
                st.write(str(e))


# ------------------------------
# FOOTER
# ------------------------------
st.markdown("---")
st.caption("Built with ❤️ using FastAPI + Streamlit + Groq + DeepSeek R1")
