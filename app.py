
import os
import streamlit as st
from groq import Groq

# EASY SETTINGS: Change these two lines if needed
APP_TITLE = "My AI Assistant"
MODEL = "openai/gpt-oss-20b"

st.set_page_config(page_title=APP_TITLE, page_icon="🤖")

st.title(APP_TITLE)
st.write("Your simple AI assistant. Choose a task and enter your text.")

# Choose what the AI should do
task = st.selectbox(
    "What would you like the AI to do?",
    ["Summarize", "Translate to Hindi", "Write"]
)

# Enter text
user_text = st.text_area(
    "Enter your text or instructions:",
    height=180,
    placeholder="Type or paste your text here..."
)

# Run the AI
if st.button("Go", type="primary"):

    if not user_text.strip():
        st.warning("Please enter some text first.")

    elif not os.environ.get("GROQ_API_KEY"):
        st.error(
            "The AI key is missing. Please add GROQ_API_KEY "
            "in your Render environment settings."
        )

    else:
        prompts = {
            "Summarize": "Summarize the following text in simple English:",
            "Translate to Hindi": "Translate the following text into Hindi:",
            "Write": "Write a short, clear and useful response based on these instructions:"
        }

        with st.spinner("The AI is working. Please wait..."):
            try:
                client = Groq(
                    api_key=os.environ.get("GROQ_API_KEY")
                )

                response = client.chat.completions.create(
                    model=MODEL,
                    messages=[
                        {
                            "role": "user",
                            "content": f"{prompts[task]}\n\n{user_text}"
                        }
                    ]
                )

                answer = response.choices[0].message.content

                st.subheader("AI Answer")
                st.write(answer)

            except Exception:
                st.error(
                    "Sorry, something went wrong. "
                    "Please try again in a moment."
                )
