import streamlit as st
st.write("Hello World")
import streamlit as st
import base64
from openai import OpenAI

st.title("실습 5: gpt-image-1-mini 이미지 생성")

# 1. 웹 페이지에서 API Key 입력
api_key = st.text_input("OpenAI API Key를 입력하세요", type="password")

# 2. 웹 페이지에서 이미지 프롬프트 입력
prompt = st.text_input("이미지 프롬프트를 입력하세요:")

# 3. 버튼을 눌렀을 때만 이미지 생성 실행
if st.button("이미지 생성"):
    if not api_key:
        st.error("먼저 API Key를 입력하세요.")
    elif not prompt.strip():
        st.error("프롬프트를 입력하세요.")
    else:
        # 슬라이드 예시의 client = OpenAI(api_key="")를
        # 여기서, 사용자가 입력한 api_key로 만듦
        client = OpenAI(api_key=api_key)

        # 슬라이드 예시와 똑같이 gpt-image-1-mini + b64_json 사용
        img = client.images.generate(
            model="gpt-image-1-mini",
            prompt=prompt,
        )

        image_bytes = base64.b64decode(img.data[0].b64_json)

        # 메모리 상의 이미지 보여주기
        st.image(image_bytes, caption="생성된 이미지")
