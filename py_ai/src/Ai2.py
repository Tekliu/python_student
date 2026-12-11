import streamlit as st
import os
from openai import OpenAI
client = OpenAI(
    api_key=os.environ.get('DEEPSEEK_API_KEY'),
    base_url="https://api.deepseek.com")
# 系统提示人格
system_prompt="You are a helpful assistant"

# 初始化聊天记录
if "messages" not in st.session_state:
    st.session_state.messages=[]

# 页面配置
st.set_page_config(page_title="AiTek", page_icon="(｡･∀･)ﾉﾞ", layout="wide")  
# AI名字
st.title("AiTek")
# 介绍
st.header("这是一个基于AI的智能助手")
st.write("你可以使用它来获取信息、回答问题、进行对话等。")
# 历史对话框s
for message in st.session_state.messages:
    st.chat_message(message["role"]).write(message["content"])

# 用户输入框

# st.sidebar.subheader("伴侣信息")
# sick_name=st.sidebar_input("请输入伴侣的姓名:",key="sick_name")
with st.sidebar:
    st.subheader("伴侣信息")
    nick_name=st.text_input("请输入伴侣的姓名:")
    nature=st.text_input("请输入伴侣的性质:")
    if nick_name:
        st.session_state.nick_name=nick_name
    if nature:
        st.session_state.nature=nature


prompt=st.chat_input("请输入你的问题:")
# 获取回复
if prompt:
    st.chat_message("user").write(prompt)#增添对话框
    st.session_state.messages.append({"role": "user", "content": prompt})#
    
    # 获取回复
    response = client.chat.completions.create(
    model="deepseek-v4-pro",
    messages=[
        {"role": "system", "content": system_prompt},
        *st.session_state.messages,       
    ],
    stream=True,

    extra_body={"thinking": {"type": "disabled"}}
 )
    
    # response的获取
    # return response.choices[0].message.content   针对非流式输出
    response_box=st.empty()
    full_reponse=""
    for chunk in response:
        if chunk.choices[0].delta.content: 
            content=chunk.choices[0].delta.content
            full_reponse+=content
            response_box.chat_message("assistant").write(full_reponse)
    # st.chat_message("assistant").write(full_reponse)#对话框
    st.session_state.messages.append({"role": "assistant", "content": full_reponse})
    
# write  正常的无对话框的
# chat_message  有对话框的
# empty()  流式输出的对话框
# st.session_state.messages  历史对话框
# chat_message("assistant").write(full_reponse)  对话框

    
