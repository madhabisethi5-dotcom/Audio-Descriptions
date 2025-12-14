import streamlit as st
from google import genai

client = genai.Client(api_key="PUT_YOUR_API_KEY")
st.title("Audio Description")
uploaded_file = st.file_uploader(
    "Upload audio file",
    type=["mp3", "wav", "m4a"]
)
if uploaded_file:
    if st.button("Describe Audio"):
        file_path = uploaded_file.name
        with open(file_path, "wb") as f:
            f.write(uploaded_file.getvalue())
        myfile = client.files.upload(file=file_path)
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=["Describe this audio clip", myfile]
        )
        st.write(response.text)
