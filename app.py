import streamlit as st
from groq import Groq 

st.set_page_config(page_title="ai_interview_assist")
st.title("AI-INTERVIEW ASSISTANT")
st.caption("Created by- Nishma parveen M")

role=st.selectbox("job role",
                  ["Python Developer","Java Developer","Data Analyst","Full stack developer"])
Key=st.secrets["GROQ_API_KEY"]
clienr=Groo(api_key=key)

promt="Generate 5 interview questions for the role of"+role

if st.button("Generate response"):
  response=client.chat.completions.create(
  model="openai-gpt-oss-120b",
  messages=[
    {
      "role":"system",
      "content":"you are a 10 years expereienced technical interviewer"
    },
    {
      "role":"user",
      "content":prompt
    }
  ],
    temperature=0.7,
    max_tokens=1000)
  
  output=response.choice[0].message.content
  st.write(output)
