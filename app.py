import streamlit as st
from google import genai

# Page configuration
st.set_page_config(
    page_title="AI Student Study Assistant",
    page_icon="🎓",
    layout="centered"
)
# Connect to Gemini AI
client = genai.Client(
    api_key=st.secrets["GEMINI_API_KEY"]
)
# Function to generate AI responses
def get_gemini_response(prompt):

    response = client.models.generate_content(
        model="gemini-3.8-flash",
        contents=prompt
    )

    return response.text
# Test Gemini connection
if st.button("Test Gemini Connection"):
    try:
        result = get_gemini_response("Say Hello to my Study Assistant!")

        st.success("Gemini connected successfully!")
        st.write(result)

    except Exception as e:
        st.error(f"Error: {e}")
# Main heading
st.title("🎓 AI-Powered Student Study Assistant")

st.write(
    "Your smart learning partner! "
    "Ask questions, generate notes and understand difficult topics."
)

# Sidebar
st.sidebar.title("Study Tools")

option = st.sidebar.selectbox(
    "Choose a feature:",
    [
        "AI Study Chatbot",
        "Notes Generator",
        "Text Summarizer",
        "Simple Explanation"
    ]
)

# Main application
st.header(option)

if option == "AI Study Chatbot":
    user_input = st.text_area(
        "Enter your question:"
    )

elif option == "Notes Generator":
    user_input = st.text_input(
        "Enter the topic for notes:"
    )

elif option == "Text Summarizer":
    user_input = st.text_area(
        "Paste your study material:"
    )

else:
    user_input = st.text_area(
        "Enter a difficult topic:"
    )

# Submit button
# Generate AI response
if st.button("Generate"):

    if user_input.strip():

        try:
            with st.spinner("AI is preparing your answer..."):

                if option == "AI Study Chatbot":
                    prompt = f"Answer this student's question clearly: {user_input}"

                elif option == "Notes Generator":
                    prompt = f"Generate organized study notes with headings and bullet points on: {user_input}"

                elif option == "Text Summarizer":
                    prompt = f"Summarize this study material into important points: {user_input}"

                else:
                    prompt = f"Explain this topic in very simple language with examples: {user_input}"

                answer = get_gemini_response(prompt)

            st.subheader("AI Generated Response")
            st.write(answer)

        except Exception as e:
            st.error(f"Unable to generate a response right now: {e}")

    else:
        st.warning("Please enter some text first.")