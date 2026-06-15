import streamlit as st
from file_reader import read_project_files
from readme_generator import generate_readme

st.set_page_config(
    page_title="AI README Generator",
    page_icon="🤖"
)

st.title("🤖 AI README Generator")

st.write(
    "Generate professional README files automatically."
)

folder_path = st.text_input(
    "Enter Project Folder Path"
)

if st.button("Generate README"):

    if folder_path == "":
        st.warning("Please enter folder path.")

    else:

        with st.spinner("Reading files..."):

            content = read_project_files(folder_path)

        with st.spinner("Generating README using AI..."):

            readme = generate_readme(content)

        st.success("README Generated Successfully!")

        st.markdown(readme)

        st.download_button(
            label="Download README",
            data=readme,
            file_name="README.md",
            mime="text/markdown"
        )