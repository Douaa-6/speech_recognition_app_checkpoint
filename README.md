# Speech Recognition App - Checkpoint

This is a Streamlit app that transcribes your speech using Google or Sphinx APIs.

## Features
- Record your voice (macOS safe, no PyAudio)
- Select API (Google / Sphinx)
- Choose language (en-US, fr-FR, etc.)
- Save and download transcription

## Requirements
- Python 3.10
- Libraries: streamlit, speechrecognition, sounddevice, scipy, pocketsphinx

Install dependencies:

```bash
pip install streamlit speechrecognition sounddevice scipy pocketsphinx
