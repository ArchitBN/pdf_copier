import streamlit as st
import PyPDF2
from io import BytesIO

# Title and description
st.set_page_config(page_title="PDF Copier", page_icon="📄")
st.title("📄 PDF Copier")
st.write("Upload a PDF and download a clean, unlocked copy (same contents).")

# File uploader
uploaded_file = st.file_uploader("Choose a PDF file", type="pdf")

if uploaded_file is not None:
    try:
        # Read the PDF
        reader = PyPDF2.PdfReader(uploaded_file)
        writer = PyPDF2.PdfWriter()

        for page in reader.pages:
            writer.add_page(page)

        # Save to a BytesIO buffer
        output_pdf = BytesIO()
        writer.write(output_pdf)
        output_pdf.seek(0)

        st.success("✅ PDF copied successfully! Click below to download:")

        # Download button
        st.download_button(
            label="⬇️ Download Copied PDF",
            data=output_pdf,
            file_name="copied.pdf",
            mime="application/pdf"
        )

    except Exception as e:
        st.error(f"An error occurred: {e}")
else:
    st.info("👆 Upload a PDF above to start.")
