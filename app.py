import streamlit as st
from pathlib import Path

from repo_tools.file_loader import extract_zip_safely
from repo_tools.file_tree import (
    build_tree_text,
    get_relative_paths,
    get_repo_stats,
)
from repo_tools.safe_reader import read_file_with_line_numbers


st.set_page_config(
    page_title="Agentic Codebase Assistant",
    page_icon="🤖",
    layout="wide",
)

st.title("Agentic Codebase Intelligence & Bug-Fix Assistant")
st.caption("MVP: Repo Upload + File Tree + Safe File Reader")


if "repo_path" not in st.session_state:
    st.session_state.repo_path = None

if "selected_file" not in st.session_state:
    st.session_state.selected_file = None


st.sidebar.header("Upload Repository")

uploaded_zip = st.sidebar.file_uploader(
    "Upload a GitHub repository ZIP file",
    type=["zip"],
)

if uploaded_zip is not None:
    try:
        repo_path = extract_zip_safely(uploaded_zip)
        st.session_state.repo_path = repo_path
        st.sidebar.success("Repo uploaded and extracted successfully!")
    except Exception as e:
        st.sidebar.error(f"Failed to extract repo: {e}")


if st.session_state.repo_path is None:
    st.info("Upload a repository ZIP file from the sidebar to begin.")
    st.stop()


repo_path = Path(st.session_state.repo_path)

st.subheader("Repository Overview")

stats = get_repo_stats(repo_path)

col1, col2 = st.columns(2)

with col1:
    st.metric("Total readable files", stats["total_files"])

with col2:
    st.write("**File types:**")
    st.write(stats["extension_count"])


st.divider()

left_col, right_col = st.columns([1, 2])

with left_col:
    st.subheader("File Tree")

    tree_text = build_tree_text(repo_path)
    st.text(tree_text)

    st.subheader("Select File")

    relative_files = get_relative_paths(repo_path)

    selected_file = st.selectbox(
        "Choose a file to read",
        relative_files,
    )

    st.session_state.selected_file = selected_file


with right_col:
    st.subheader("File Preview")

    if st.session_state.selected_file:
        st.write(f"**Selected file:** `{st.session_state.selected_file}`")

        try:
            file_content = read_file_with_line_numbers(
                repo_path,
                st.session_state.selected_file,
            )

            st.code(file_content, language="python")

        except Exception as e:
            st.error(f"Could not read file: {e}")