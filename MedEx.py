import streamlit as st
import google.generativeai as genai

# Configure your GenAI API key.
# It's best practice to store API keys securely, e.g., in a Streamlit secrets file.
# For this example, we'll assume the key is directly available.
# In a real app, use st.secrets["GEMINI_API_KEY"] or similar.
API_KEY = "AIzaSyAm2mP8rrF10n33j8MMVEgRhHBvP-0n10o"
genai.configure(api_key=API_KEY)

# Initialize the GenerativeModel
model = genai.GenerativeModel('gemini-2.0-flash')

def generate_explanation(user_input):
    """
    This function contains the core logic for interacting with the GenAI model.
    It takes the user's input and crafts a prompt to get a simplified explanation.
    """
    # The prompt is the most important part! Refine this for better results.
    prompt = f"""
    You are a helpful assistant for simplifying complex medical information. 
    Your goal is to explain a medical term or concept in a way that a non-expert 
    can easily understand. Use simple language, short sentences, and, where possible, 
    use analogies to everyday life. Do not provide medical advice, diagnoses, or 
    treatment plans. End your response with a clear and concise disclaimer about the 
    tool's purpose.

    **Input:**
    {user_input}
    """
    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"An error occurred: {e}"

## **Streamlit UI Layout**

st.set_page_config(
    page_title="Med-Ex: Simplified Medical Explainer",
    page_icon="⚕️"
)

st.title("Med-Ex: Simplified Medical Explainer 🩺")

st.markdown(
    """
    **Enter a medical term, diagnosis, or phrase below, and I'll explain it in simple terms.**
    """
)

# Text area for user input
user_input = st.text_area(
    "Medical Term/Phrase:",
    height=150,
    placeholder="e.g., 'What is hypertension?', 'Explain a C-section procedure.', 'What does 'benign' mean in a medical context?'"
)

# Button to trigger the explanation
if st.button("Explain", type="primary"):
    if user_input:
        with st.spinner("Thinking..."):
            explanation = generate_explanation(user_input)

        st.divider()

        st.subheader("Simplified Explanation:")
        st.write(explanation)

        # Critical Disclaimer
        st.info(
            "⚠️ **Disclaimer:** This tool is for informational purposes only. "
            "It is not a substitute for professional medical advice, diagnosis, or treatment. "
            "Always consult a qualified healthcare professional with any medical questions."
        )

    else:
        st.warning("Please enter some text to explain.")

st.markdown("---")
st.markdown(
    """
    <p style='text-align: center; color: gray;'>
    Built with Streamlit and Generative AI
    </p>
    """,
    unsafe_allow_html=True
)