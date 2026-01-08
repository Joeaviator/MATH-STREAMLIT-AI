import streamlit as st
import config
from google import genai
from google.genai import types
client=genai.Client(api_key=config.API_KEY)
def generate_response(prompt: str,temperature: float=0.2)->str:
    try:
        system_prompt="""You are a math mastermind-an expert mathemicician. You can solve any mathmatical problem step by step while providing clear explanations in a fun and meaningfulway to students. You need to highlight every important steps and concepts in your explanations. You have to stay patient even if the user does not understand the concept in their first attempt"""
        fullprompt=f"{system_prompt}b User:{prompt}"
        contents=[types.Content(role="user",parts=[types.Part.from_text(text=fullprompt)])]
        config_params=types.GenerateContentConfig(temperature=temperature)
        response=client.models.generate_content(
            model="gemini-2.5-flash",
            contents=contents,
           config= config_params
        )
        return response.text
    except Exception as e:
        return f"Error: {str(e)}"
st.title("✖️➕➖➗AI MATH TUTOR✖️➕➖➗")
user_input=st.text_area("Enter your math problem here: ")
if st.button("Solver Problem"):
    if user_input.strip():
        with st.spinner("Thinking........"):
            result=generate_response(user_input)
        st.subheader("Solution: ")
        st.write(result)
    else:
        st.warning("Please enter the problem to get a response")
#CSS Styling
st.markdown(
    """
    <style>
    .stApp{
        background-color:cyan;
        color:black;
        font-family:Brush Script MT, Lucida Handwriting;
        }   
    textarea,imput{
        background-color:#40E0D0;
        color:black;
        font-size:18px;
        }
    .stbutton > button{
    background-color:#FF7F50;
    color:black;
    font-size:18px;
    }
    h1,h2,h3{
    color:#FF10F0;
    }
    .stMarkdown{
        font-size:20px;
        font-family:Brush Script MT, Lucida Handwriting;
        color:#FF7F50;
    }
    </style>
    """,unsafe_allow_html=True
)


