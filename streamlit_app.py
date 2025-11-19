import streamlit as st
st.write("Hello World")
import streamlit as st
import base64
from openai import OpenAI

st.title("실습 5: gpt-image-1-mini 이미지 생성")

api_key = st.text_input("OpenAI API Key를 입력하세요", type="password")

prompt = st.text_input("이미지 프롬프트를 입력하세요:")

if st.button("이미지 생성"):
    if not api_key:
        st.error("먼저 API Key를 입력하세요.")
    elif not prompt.strip():
        st.error("프롬프트를 입력하세요.")
    else:

        client = OpenAI(api_key=api_key)

        img = client.images.generate(
            model="gpt-image-1-mini",
            prompt=prompt,
        )

        image_bytes = base64.b64decode(img.data[0].b64_json)

        st.image(image_bytes, caption="생성된 이미지")
