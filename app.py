import streamlit as st
from patch_analyzer import analyze_patch
from repo_manager import clone_repo
from patch_applier import apply_patch

st.title("Patch Validation AI")
repo_url = st.text_input("Git Repository URL")

patch_file = st.file_uploader("Upload Patch File")

if st.button("Run Validation"):

    if repo_url and patch_file:
        repo_path = clone_repo(repo_url)
        patch_text = patch_file.read().decode("utf-8")

         # save patch temporarily
        with open("temp.patch", "w") as f:
            f.write(patch_text)

        analysis = analyze_patch(patch_text)
        patch_result = apply_patch(repo_path,"temp.patch")

        st.subheader("AI Analysis")
        st.write(analysis)

        st.subheader("Patch Apply Result")
        st.write(patch_result)