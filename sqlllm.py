#Importing Required Libraries
import os 
from dotenv import load_dotenv
import streamlit as st 
import sqlite3
import google.generativeai as genai

#Load all the environment variables from .env file 
load_dotenv() 

#Configure api key 
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

#Create function to load model and provide queries to response 

def get_response(question, prompt):
    model = genai.GenerativeModel("gemini-2.5-flash")
    response = model.generate_content([prompt[0], question])
    return response.text 


#Function to retrieve the query from database 
# def text_sql_query(sql, db):
#     conn= sqlite3.connect(db)
#     cur= conn.cursor()
#     cur.execute(sql)
#     rows = cur.fetchall()
#     conn.commit()
#     conn.close()
#     for row in rows:
#         print(row)
#     return row
def text_sql_query(query, db_path):
    row = None  # initialize to avoid UnboundLocalError
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        cursor.execute(query)
        rows = cursor.fetchall()  # or fetchone()
        conn.close()
       # Convert rows to a list of strings for display
        result = [str(row) for row in rows]

        return result  # always a list

    except sqlite3.Error as e:
        print(f"SQLite error: {e}")
        return []  # return empty list on error

    except Exception as e:
        print(f"Unexpected error: {e}")
        return []  # return empty list on unexpected errors



## Define Your Prompt
prompt=[
    """
    You are an expert in converting English questions to SQL query!
    The SQL database has the name STUDENT and has the following columns - NAME, CLASS, 
    SECTION \n\nFor example,\nExample 1 - How many entries of records are present?, 
    the SQL command will be something like this SELECT COUNT(*) FROM STUDENT ;
    \nExample 2 - Tell me all the students studying in Data Science class?, 
    the SQL command will be something like this SELECT * FROM STUDENT 
    where CLASS="Data Science"; 
    also the sql code should not have ``` in beginning or end and sql word in output

    """
]

##Streamlit App

st.set_page_config(page_title="I can retrieve any SQL query.")
st.header("Groq App to Retrieve SQL Data")

question= st.text_input("Input: ", key="input")

submit= st.button("Ask the question.")

#If submit is clicked 
if submit:
    response= get_response(question, prompt)
    print(response)
    response= text_sql_query(response, "student.db")
    st.subheader("The response is: ")
    for row in response:
        print(row)
        st.header(row)

