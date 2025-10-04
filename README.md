📝 AI-Powered Text Summarizer
This project is an AI-powered text summarization tool built for an internship assignment. The application takes a body of text (like an article or paragraph) as input and uses a sophisticated AI model to generate a concise, abstractive summary.

✨ Features
Abstractive Summarization: Utilizes the facebook/bart-large-cnn model to generate new, human-like summaries rather than just extracting sentences.

Interactive Web UI: A clean, user-friendly interface built with Streamlit that allows for easy text input and clear output.

Secure by Design: Protects the Hugging Face API token using environment variables, ensuring no secrets are exposed in the source code.

User-Friendly Feedback: Includes loading spinners and clear error messages to enhance the user experience.

🛠️ Tech Stack
Language: Python 3

Framework: Streamlit

AI Model API: Hugging Face Inference API (facebook/bart-large-cnn)

Core Libraries: requests, python-dotenv, streamlit

🚀 How to Run Locally
Prerequisites
Python 3.8+

Git

Setup Instructions
Clone the Repository:

git clone [https://github.com/janhvisingh22/Intern-Assignment-Text-Summarizer]
cd Intern-Assignment-Text-Summarizer

Install Dependencies:
It's highly recommended to use a virtual environment.

# Create and activate a virtual environment (optional but good practice)
python -m venv venv
source venv/bin/activate # On Windows, use `venv\Scripts\activate`

# Install required packages
pip install streamlit requests python-dotenv

Configure API Token:
Create a file named .env in the root of the project and add your Hugging Face API token:

API_TOKEN="YOUR API KEY"

Launch the App:

streamlit run summarizer_app.py

📝 My Development Journey & Learnings
For this assignment, I initially considered building a Q&A bot but decided to pivot to a Text Summarizer to tackle a different kind of NLP task.

Choosing the Right Model: I learned that different AI tasks require different models. I researched Hugging Face and selected facebook/bart-large-cnn because it is highly regarded for abstractive summarization. This taught me the importance of choosing the right tool for the job.

Improving User Experience: I realized that API calls can sometimes be slow. To improve the user experience, I implemented a st.spinner to show a loading message. This small addition makes the app feel more professional and responsive.

Robust Error Handling: I added checks to ensure the API key was loaded correctly and to handle non-200 responses from the API. This makes the application more stable and easier to debug.

This project was a fantastic learning experience in building a complete, user-facing AI application from scratch.