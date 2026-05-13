import streamlit as st

st.set_page_config(page_title="팀 유틸 도구", page_icon="🛠️", layout="centered")

st.title("🛠️ 팀 유틸 도구")
st.caption("자주 쓰는 도구 모음이에요. 왼쪽 사이드바에서 선택하세요.")

st.divider()

st.subheader("📄 PDF")
st.page_link("pages/1_pdf_compress.py", label="PDF 압축기", icon="📦")

# 나중에 도구 추가할 때 여기에 한 줄씩 추가하면 됨
# st.page_link("pages/2_pdf_merge.py", label="PDF 합치기", icon="📎")