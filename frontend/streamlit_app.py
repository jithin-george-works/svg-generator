import streamlit as st
from utils.api_client import APIClient

st.set_page_config(page_title="SVG Code Generator", layout="wide")

# Initialize API client
api = APIClient("http://localhost:8000")

st.title("🎨 SVG Code Generator")

# Sidebar for config
st.sidebar.header("⚙️ Settings")
provider = st.sidebar.selectbox("Provider", ["openai", "anthropic", "google", "ollama", "openrouter"])
model = st.sidebar.text_input("Model", value="gpt-4o-mini")
api_key = st.sidebar.text_input("API Key", type="password")

st.divider()

# --- Generate SVG ---
st.subheader("🖌️ Generate New SVG")
instructions = st.text_area("Enter instructions for SVG generation")

if st.button("Generate SVG"):
    with st.spinner("Generating SVG..."):
        result = api.generate_svg(provider, model, api_key, instructions)
        svg_code = result["svg"]
        st.code(svg_code, language="xml")
        st.download_button("⬇️ Download SVG", svg_code, "generated.svg", "image/svg+xml")
        st.components.v1.html(svg_code, height=600)

st.divider()

# --- Modify SVG ---
st.subheader("✏️ Modify Existing SVG")
svg_input = st.text_area("Paste existing SVG code here")
modify_instructions = st.text_area("Enter modification instructions")

if st.button("Modify SVG"):
    with st.spinner("Modifying SVG..."):
        result = api.modify_svg(provider, model, api_key, svg_input, modify_instructions)
        svg_code = result["svg"]
        st.code(svg_code, language="xml")
        st.download_button("⬇️ Download Modified SVG", svg_code, "modified.svg", "image/svg+xml")
        st.components.v1.html(svg_code, height=600)
