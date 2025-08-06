
import streamlit as st
from deep_translator import GoogleTranslator
from gtts import gTTS

# CONFIGURATION STREAMLIT 
st.set_page_config(
    page_title=" Translator Assistant",
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="auto",
)
st.title("🌍 Language Translation Tool")
st.write("\n"*3)
col1 , col2 =st.columns(2)

# Translator

languages = {
    "automatic" : "auto",
    "English": "en",
    "Spanish": "es",
    "French": "fr",
    "Arabic": "ar",
    "Italian": "it",
    "Chinese (Simplified)": "zh-CN",
    "Bengali": "bn",
    "Russian": "ru",
    "Portuguese": "pt",
    "Hindi": "hi",
    "Urdu": "ur",
    "Indonesian": "id",
    "German": "de",
    "Japanese": "ja",
    "Swahili": "sw",
    "Marathi": "mr",
    "Telugu": "te",
    "Turkish": "tr",
    "Vietnamese": "vi",
    "Korean": "ko",
    "Dutch": "nl",
    "Swedish": "sv",
    "Norwegian": "no",
    "Danish": "da",
    "Finnish": "fi"
}


with col1 : 
    text_to_translate = st.text_area("Enter text:")
    source_lang = st.selectbox("Source Language", list(languages.keys()))
    target_lang = st.selectbox("Target Language", list(languages.keys())[1:])  


if st.button("Translate"):
    with col2:
        if text_to_translate.strip() == "":
            st.warning("Please enter some text to translate.")
        else:
            try:
                result = GoogleTranslator(source=languages[source_lang], target=languages[target_lang]).translate(text_to_translate)
                tts = gTTS(result, lang=languages[target_lang])
                tts.save("translated.mp3")
                st.write("\n"*10)
                st.subheader("🎯 Translated Text:")
                st.write("\n"*3)
                st.success(result)
                st.audio("translated.mp3", format="audio/mp3")
            except Exception as e:
                st.error(f"❌ An error occurred: {e}")
