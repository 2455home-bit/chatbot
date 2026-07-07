import streamlit as st
from openai import OpenAI

st.set_page_config(page_title="AI 챗봇", page_icon="🤖", layout="centered")

st.title("🤖 AI 챗봇")
st.caption("OpenAI GPT 기반 챗봇입니다.")

# 사이드바: API 키 및 설정
with st.sidebar:
    st.header("⚙️ 설정")
    api_key = st.secrets["OPENAI_API_KEY"]
    model = "gpt-4o-mini"
    st.info(f"모델: {model}")
    temperature = st.slider("창의성 (Temperature)", 0.0, 2.0, 0.7, 0.1)
    system_prompt = st.text_area(
        "시스템 프롬프트",
        value="당신은 친절하고 유능한 AI 어시스턴트입니다. 한국어로 답변해주세요.",
        height=100,
    )
    if st.button("대화 초기화", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

# 메시지 히스토리 초기화
if "messages" not in st.session_state:
    st.session_state.messages = []

# 이전 대화 표시
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# 사용자 입력
if prompt := st.chat_input("메시지를 입력하세요..."):
    # 사용자 메시지 추가 및 표시
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # 어시스턴트 응답 스트리밍
    with st.chat_message("assistant"):
        client = OpenAI(api_key=api_key)
        messages = [{"role": "system", "content": system_prompt}] + st.session_state.messages

        stream = client.chat.completions.create(
            model=model,
            messages=messages,
            temperature=temperature,
            stream=True,
        )
        response = st.write_stream(stream)

    st.session_state.messages.append({"role": "assistant", "content": response})
