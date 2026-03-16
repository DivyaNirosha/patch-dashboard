import streamlit as st
from patch_analyzer import analyze_patch
from repo_manager import clone_repo

st.title("Patch Validation AI")
repo_url = st.text_input("Git Repository URL")

patch_file = st.file_uploader("Upload Patch File")

if st.button("Run Validation"):

    if repo_url and patch_file:
        repo_path = clone_repo(repo_url)
        patch_text = patch_file.read().decode("utf-8")

        result = analyze_patch(patch_text)

        st.subheader("AI Analysis")
        st.write(result)