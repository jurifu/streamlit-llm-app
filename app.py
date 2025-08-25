from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.environ["OPENAI_API_KEY"]

import streamlit as st
from dotenv import load_dotenv
import os
from langchain_openai import ChatOpenAI
from langchain.schema import SystemMessage, HumanMessage

# 環境変数読み込み
load_dotenv()
api_key = os.environ["OPENAI_API_KEY"]

# LLM関数定義
def get_llm_response(user_input, expert_type):
    if expert_type == "健康アドバイザー":
        system_prompt = "You are a health advisor. Provide safe and professional advice."
    elif expert_type == "旅行プランナー":
        system_prompt = "You are a travel planner. Provide detailed travel recommendations."
    else:
        system_prompt = "You are a helpful assistant."

    llm = ChatOpenAI(model_name="gpt-4o-mini", temperature=0)
    messages = [
        SystemMessage(content=system_prompt),
        HumanMessage(content=user_input)
    ]
    result = llm(messages)
    return result.content

# Streamlit UI
st.title("LLM Webアプリ")
st.write("テキストを入力し、専門家タイプを選択して送信してください。")

user_input = st.text_input("質問内容を入力してください:")
expert_type = st.radio("専門家タイプを選択してください:", 
                       ["健康アドバイザー", "旅行プランナー"])

if st.button("送信"):
    if user_input:
        response = get_llm_response(user_input, expert_type)
        st.write("### 回答結果")
        st.write(response)
    else:
        st.warning("質問内容を入力してください。")
