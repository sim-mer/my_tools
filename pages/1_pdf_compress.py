import streamlit as st
import fitz
import io

st.set_page_config(page_title="PDF 압축기", page_icon="📦", layout="centered")

st.title("📦 PDF 압축기")
st.caption("PDF 파일을 업로드하면 압축해서 다운로드할 수 있어요.")

st.divider()

# ── 파일 업로드 ──────────────────────────────────────────
uploaded_file = st.file_uploader("PDF 파일 선택", type=["pdf"])

# ── 압축 설정 ────────────────────────────────────────────
st.subheader("압축 설정")
col1, col2 = st.columns(2)

with col1:
    dpi = st.slider("DPI", min_value=72, max_value=300, value=150,
                    help="낮을수록 파일이 작아져요")
with col2:
    quality = st.slider("품질", min_value=30, max_value=95, value=85,
                        help="낮을수록 파일이 작아져요")

st.divider()

# ── 압축 실행 ────────────────────────────────────────────
if uploaded_file is not None:
    original_size_mb = len(uploaded_file.getvalue()) / 1024 / 1024
    st.info(f"원본 파일 크기: **{original_size_mb:.1f}MB**")

    if st.button("압축 시작", type="primary", use_container_width=True):
        with st.spinner("압축 중..."):
            try:
                pdf_bytes = uploaded_file.getvalue()
                doc = fitz.open(stream=pdf_bytes, filetype="pdf")
                total = len(doc)
                result = fitz.open()

                progress_bar = st.progress(0, text="처리 중...")

                for i, page in enumerate(doc):
                    mat = fitz.Matrix(dpi / 72, dpi / 72)
                    pix = page.get_pixmap(matrix=mat, alpha=False)
                    jpeg_bytes = pix.tobytes("jpeg", jpg_quality=quality)

                    img_pdf  = fitz.open()
                    img_page = img_pdf.new_page(
                        width=page.rect.width, height=page.rect.height)
                    img_page.insert_image(img_page.rect, stream=jpeg_bytes)
                    result.insert_pdf(img_pdf)

                    progress_bar.progress(
                        (i + 1) / total,
                        text=f"처리 중... {i+1} / {total} 페이지")

                output_buffer = io.BytesIO()
                result.save(output_buffer, garbage=4, deflate=True)
                output_bytes = output_buffer.getvalue()
                doc.close()

                compressed_size_mb = len(output_bytes) / 1024 / 1024
                ratio = (1 - compressed_size_mb / original_size_mb) * 100

                progress_bar.empty()
                st.success(
                    f"완료!  {original_size_mb:.1f}MB  →  "
                    f"{compressed_size_mb:.1f}MB  ({ratio:.0f}% 감소)")

                output_filename = uploaded_file.name.replace(".pdf", "_compressed.pdf")
                st.download_button(
                    label="📥 압축된 PDF 다운로드",
                    data=output_bytes,
                    file_name=output_filename,
                    mime="application/pdf",
                    use_container_width=True)

            except Exception as e:
                st.error(f"오류가 발생했어요: {str(e)}")
else:
    st.button("압축 시작", type="primary", use_container_width=True, disabled=True)