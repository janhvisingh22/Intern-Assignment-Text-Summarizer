import streamlit as st
import requests
import os
from dotenv import load_dotenv

#Load Environment Variables
# This line loads the API_TOKEN from your .env file.
load_dotenv()

API_TOKEN = os.getenv("API_TOKEN")

#Model Configuration
# We are now pointing to a model specifically designed for summarization.
# 'facebook/bart-large-cnn' is a popular and effective choice.
API_URL = "https://api-inference.huggingface.co/models/facebook/bart-large-cnn"

# Check if the API token is available
if not API_TOKEN:
    st.error("API Token not found! Please ensure you have a .env file with your Hugging Face token.")
    st.stop() # Stop the app if the key is not available

headers = {"Authorization": f"Bearer {API_TOKEN}"}

#API Query Function
def query(payload):
    """Sends the text to the Hugging Face API for summarization."""
    response = requests.post(API_URL, headers=headers, json=payload)
    # Add error handling for the API response
    if response.status_code != 200:
        st.error(f"API request failed with status code {response.status_code}: {response.text}")
        return None
    return response.json()

#Streamlit User Interface

st.set_page_config(layout="wide", page_title="AI Text Summarizer")

st.title("AI-Powered Text Summarizer")
st.write("Enter a paragraph or an article, and the AI will generate a concise summary.")

# Large text area for user input
input_text = st.text_area("Enter your text here:", height=250, placeholder="Paste your article or paragraph...")

if st.button("Generate Summary"):
    if not input_text.strip():
        st.warning("Please enter some text to summarize.")
    else:
        # Show a spinner while the API is processing
        with st.spinner("The AI is summarizing your text... Please wait."):
            
            # The payload for this model is simpler than the Q&A bot
            api_payload = {"inputs": input_text}
            
            output = query(api_payload)
            
            # Display the result
            if output and isinstance(output, list) and 'summary_text' in output[0]:
                st.subheader("Summary:")
                st.success(output[0]['summary_text'])
            else:
                # Handle cases where the API returns an error or unexpected format
                st.error("Sorry, something went wrong with the summarization. Please try again or check the console for errors.")
                print(f"Unexpected API response: {output}")
