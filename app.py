from dotenv import load_dotenv

load_dotenv()

import streamlit as st
from langchain_openai import ChatOpenAI
from langchain.schema import SystemMessage, HumanMessage
import os
llm = ChatOpenAI(model_name="gpt-4o-mini", temperature=0)

st.title("サンプルアプリ②: 少し複雑なWebアプリ")

st.write("##### 動作モード1: ファッションの専門家")
st.write("ファッションの専門家になりきって、ユーザーの質問に答えます。")
st.write("##### 動作モード2: 歴史の専門家")
st.write("歴史の専門家になりきって、ユーザーの質問に答えます。")

selected_item = st.radio(
    "動作モードを選択してください。",
    ["ファッションの専門家", "歴史の専門家"]
)

st.divider()

if selected_item == "ファッションの専門家":
    input_message = st.text_input(label="ファッションに関する質問を入力してください。")
    messages = [
    SystemMessage(content="あなたは優秀なファッションスタイリストです。"),
    HumanMessage(content=input_message),
    ]
    result = llm(messages)

else:
    input_message = st.text_input(label="歴史に関する質問を入力してください。")
    messages = [
    SystemMessage(content="あなたは優秀な歴史の専門家です。"),
    HumanMessage(content=input_message),
    ]
    result = llm(messages)
if st.button("実行"):
    st.divider()

    if selected_item == "ファッションの専門家" or selected_item == "歴史の専門家":
        if input_message:
            st.write(result.content)