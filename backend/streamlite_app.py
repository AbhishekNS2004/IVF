import streamlit as st
from googletrans import Translator

st.title("Language Translator Dashboard")

text = st.text_area("Enter text to translate")
src_lang = st.selectbox("From", ["en", "es", "fr", "de"])
dest_lang = st.selectbox("To", ["es", "fr", "en", "de"])

if st.button("Translate"):
    translator = Translator()
    translation = translator.translate(text, src=src_lang, dest=dest_lang)
    
    st.subheader("Result")
    st.write(f"**Original ({src_lang}):** {text}")
    st.write(f"**Translated ({dest_lang}):** {translation.text}")
    st.write(f"**Pronunciation:** {translation.pronunciation or 'N/A'}")