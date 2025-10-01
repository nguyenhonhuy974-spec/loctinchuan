import streamlit as st
from filter_rules import apply_rules

st.set_page_config(page_title="Bộ lọc quy tắc", layout="centered")
st.title("✨ Bộ lọc quy tắc")

input_text = st.text_area("Nhập chuỗi cần xử lý:", "", height=150)

if st.button("Xử lý"):
    if input_text.strip():
        result = apply_rules(input_text)
        st.subheader("Kết quả:")
        st.code(result, language="text")

        copy_js = f"""
        <script>
        function copyToClipboard() {{
            navigator.clipboard.writeText("{result}");
            alert("✅ Đã sao chép kết quả!");
        }}
        </script>
        <button onclick="copyToClipboard()">📋 Sao chép</button>
        """
        st.components.v1.html(copy_js, height=50)
    else:
        st.warning("⚠️ Vui lòng nhập dữ liệu trước khi xử lý!")