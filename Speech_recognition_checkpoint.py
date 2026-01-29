import streamlit as st
import speech_recognition as sr
import sounddevice as sd
from scipy.io.wavfile import write
import tempfile
import numpy as np

# --------------------------
# Function to record and transcribe speech
# --------------------------
def transcribe_speech(api="Google", language="en-US", duration=5):
    r = sr.Recognizer()
    
    st.info(f" Recording for {duration} seconds...")
    
    fs = 44100  # Sample rate
    recording = sd.rec(int(duration * fs), samplerate=fs, channels=1, dtype='int16')
    sd.wait()
    
    # Save recording to temporary WAV file
    tmpfile = tempfile.NamedTemporaryFile(suffix=".wav", delete=False)
    write(tmpfile.name, fs, recording)
    
    with sr.AudioFile(tmpfile.name) as source:
        audio_text = r.record(source)
    
    st.info("📝 Transcribing...")
    
    try:
        if api == "Google":
            text = r.recognize_google(audio_text, language=language)
        elif api == "Sphinx":
            text = r.recognize_sphinx(audio_text)
        else:
            text = " API not supported."
    except sr.RequestError:
        text = " Could not request results. Check your internet."
    except sr.UnknownValueError:
        text = "Could not understand audio."
    except Exception as e:
        text = f" Error: {str(e)}"
    
    return text

# --------------------------
# Main Streamlit App
# --------------------------
def main():
    st.title(" Speech Recognition App ")
    
    st.write("Press Record to start speaking:")
    
    # --------------------------
    # Sidebar settings
    # --------------------------
    st.sidebar.header("Settings")
    
    api_choice = st.sidebar.selectbox("Select Speech Recognition API", ["Google", "Sphinx"])
    
    language_choice = st.sidebar.selectbox("Select Language", ["en-US", "fr-FR", "es-ES", "de-DE", "ar-SA"])
    
    duration = st.sidebar.slider("Recording Duration (seconds)", 1, 20, 5)
    
    # --------------------------
    # Record button
    # --------------------------
    if st.button(" Record"):
        text = transcribe_speech(api=api_choice, language=language_choice, duration=duration)
        st.success(" Transcription complete")
        st.write("**Transcribed Text:**")
        st.write(text)
        
        # Save transcription
        if st.button(" Save Transcription"):
            file_name = "transcription.txt"
            with open(file_name, "w", encoding="utf-8") as f:
                f.write(text)
            st.success(f"Saved transcription as `{file_name}`")
            st.download_button(
                label=" Download Transcription",
                data=text,
                file_name="transcription.txt",
                mime="text/plain"
            )

if __name__ == "__main__":
    main()
