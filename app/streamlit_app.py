import os, json, streamlit as st
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
client = OpenAI()

PROMPTS = json.load(open(os.path.join(os.path.dirname(__file__), "prompts.json")))

st.title("Customer Support Prompt Playground")

user_input = st.text_area("Customer message")
col1, col2 = st.columns(2)

with col1:
    mode1 = st.selectbox("Mode 1", list(PROMPTS.keys()), index=0)
with col2:
    mode2 = st.selectbox("Mode 2", list(PROMPTS.keys()), index=1)

if st.button("Run"):
    for idx, mode in enumerate([mode1, mode2], start=1):
        with st.container():
            st.subheader(f"Mode: {mode}")
            resp = client.chat.completions.create(
                model=os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
                messages=[
                    {"role":"system","content":PROMPTS[mode]},
                    {"role":"user","content":user_input}
                ],
                temperature=float(os.getenv("OPENAI_TEMPERATURE","0.3"))
            )
            st.write(resp.choices[0].message.content)
