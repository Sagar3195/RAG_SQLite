# SQLite-RAG Chatbot

A simple **Retrieval-Augmented Generation (RAG)** chatbot built using LangChain, Google Generative AI, and a SQLite database for retrieving structured data using SQL.

## Features

- Uses LangChain to build the SQL-powered RAG pipeline.
- Integrates Google Generative AI (Gemini) for natural language responses.
- Connects to a SQLite database to fetch data using SQL queries.
- Automatically generates SQL from user questions.
- Returns conversational answers based on retrieved database rows.
- Web-based interface with Streamlit for easy interaction.
- Easy configuration using environment variables.

## Libraries Used

- langchain
- langchain_google_genai
- langchain-community
- mysql-connector-python
- python-dotenv
- sqlite3 (built-in Python library) 
- streamlit-for web interface

## Setup and Installation

### Clone the repository

```bash
git clone <repository_url> # Replace with actual repository URL if available
cd <repository_name> # Repository Name
```
### Create a virtual/conda environment

```bash
# Create a new conda environment named 'sqliterag' with Python 3.11 (or your preferred version and your environment name)
conda create -n sqliterag python=3.11 -y
```
### Activate the environment

```bash
conda activate sqliterag
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Environment Variables

#### Create a .env file in the project directory:
```bash
GOOGLE_API_KEY=your_google_api_key
```
### How to Run the Application 

#### Run Streamlit Application 
```bash
streamlit run sqlllm.py
```


