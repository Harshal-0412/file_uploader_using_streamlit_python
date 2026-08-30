import streamlit as st
import requests

FASTAPI_URL = "http://127.0.0.1:8000/upload"


st.title("📄 Document Upload")

st.write("Upload your document")

uploaded_file = st.file_uploader(
    "Choose a document",
    type=["pdf", "txt", "docx"]
)


if uploaded_file is not None:

    st.write(f"Selected file: **{uploaded_file.name}**")

    if st.button("Upload Document"):

        files = {
            "file": (
                uploaded_file.name,
                uploaded_file.getvalue(),
                uploaded_file.type
            )
        }

        try:

            response = requests.post(
                FASTAPI_URL,
                files=files
            )

            if response.status_code == 200:

                result = response.json()

                st.success(result["message"])

                st.write(
                    f"Original file: `{result['original_filename']}`"
                )

                st.write(
                    f"Stored file: `{result['stored_filename']}`"
                )

            else:

                st.error(
                    f"Upload failed: {response.json()['detail']}"
                )

        except requests.exceptions.ConnectionError:

            st.error(
                "Could not connect to FastAPI backend."
            )