import streamlit as st
import numpy as np
import pandas as pd
from io import BytesIO
import plotly.express as px
import plotly.graph_objects as go
import wave
import librosa
import librosa.display
import tempfile
import os

from utils.voice_processor import VoiceProcessor
from utils.model_loader import ModelLoader
from utils.data_loader import DataLoader

# ------------------------------------------------------
# Streamlit Configuration
# ------------------------------------------------------
st.set_page_config(page_title="Voice Analysis", page_icon="🎙️", layout="wide")

st.title("🎙️ Voice Analysis for Parkinson's Detection")
st.markdown("""
Analyze voice recordings using advanced signal processing and machine learning models 
to detect Parkinson's Disease indicators in speech patterns.
""")

# ------------------------------------------------------
# Initialize Processors
# ------------------------------------------------------
@st.cache_resource
def get_processors():
    return VoiceProcessor(), ModelLoader(), DataLoader()


# ------------------------------------------------------
# Load Audio File Function
# ------------------------------------------------------
def _load_audio_file(file_path):
    """Load audio file safely using wave or librosa."""
    # First, try using librosa (it supports mp3, flac, wav, etc.)
    try:
        audio_data, sr = librosa.load(file_path, sr=None)
        return audio_data, sr
    except Exception:
        # If librosa fails, fallback to basic WAV reading
        with wave.open(file_path, 'rb') as wav_file:
            frames = wav_file.readframes(-1)
            audio_data = np.frombuffer(frames, dtype=np.int16).astype(np.float32)
            audio_data = audio_data / 32768.0  # Normalize
            sr = wav_file.getframerate()
            return audio_data, sr


# ------------------------------------------------------
# Main Streamlit App
# ------------------------------------------------------
def main():
    voice_processor, model_loader, data_loader = get_processors()

    # Sidebar Controls
    with st.sidebar:
        st.markdown("### 🎛️ Analysis Controls")
        analysis_mode = st.selectbox(
            "Analysis Mode",
            ["Upload Audio File", "Real-time Recording", "Dataset Analysis"]
        )

        model_type = st.selectbox(
            "Select Model",
            ["Random Forest", "MLP Neural Network", "CNN Spectrogram", "LSTM Sequential"]
        )

        st.markdown("### 📊 Voice Features")
        show_features = st.multiselect(
            "Display Features",
            ["Jitter", "Shimmer", "Fundamental Frequency", "Harmonics", "Spectral", "All"],
            default=["All"]
        )

    # ------------------------------------------------------
    # Upload Audio File Mode
    # ------------------------------------------------------
    if analysis_mode == "Upload Audio File":
        st.markdown("### 📁 Upload Audio File")
        st.markdown("Supported formats: WAV, MP3, FLAC")

        uploaded_file = st.file_uploader(
            "Choose an audio file",
            type=['wav', 'mp3', 'flac'],
            help="Upload a voice recording for analysis"
        )

        if uploaded_file is not None:
            with tempfile.NamedTemporaryFile(delete=False, suffix=f".{uploaded_file.name.split('.')[-1]}") as tmp_file:
                tmp_file.write(uploaded_file.getvalue())
                tmp_path = tmp_file.name

            try:
                audio_data, sr = _load_audio_file(tmp_path)

                # Display waveform
                col1, col2 = st.columns([2, 1])
                with col1:
                    st.markdown("#### 🔊 Audio Waveform")
                    fig = px.line(
                        x=np.linspace(0, len(audio_data) / sr, len(audio_data)),
                        y=audio_data,
                        title="Audio Waveform",
                        labels={'x': 'Time (seconds)', 'y': 'Amplitude'}
                    )
                    st.plotly_chart(fig, use_container_width=True)
                    st.audio(uploaded_file, format='audio/wav')

                with col2:
                    st.markdown("#### 📈 Audio Properties")
                    st.metric("Duration", f"{len(audio_data)/sr:.2f} sec")
                    st.metric("Sample Rate", f"{sr} Hz")
                    st.metric("Channels", "Mono")
                    st.metric("File Size", f"{len(uploaded_file.getvalue())/1024:.1f} KB")

                # ------------------------------------------------------
                # Feature Extraction
                # ------------------------------------------------------
                if st.button("🔬 Analyze Voice Features", use_container_width=True):
                    with st.spinner("Extracting voice features..."):
                        features = voice_processor.extract_features(audio_data, sr)
                        if features is not None:
                            st.markdown("### 📊 Extracted Voice Features")

                            # Core feature display
                            jitter_shimmer_data = pd.DataFrame({
                                'Feature': ['Jitter RAP', 'Jitter PPQ5', 'Shimmer', 'Shimmer APQ3'],
                                'Value': [
                                    features.get('jitter_rap', 0),
                                    features.get('jitter_ppq5', 0),
                                    features.get('shimmer', 0),
                                    features.get('shimmer_apq3', 0)
                                ]
                            })
                            fig = px.bar(jitter_shimmer_data, x='Feature', y='Value', title="Jitter & Shimmer Analysis")
                            st.plotly_chart(fig, use_container_width=True)

                            # ------------------------------------------------------
                            # Spectrogram Visualization
                            # ------------------------------------------------------
                            st.markdown("### 🎵 Spectrogram Analysis")
                            stft = librosa.stft(audio_data)
                            spectrogram = np.abs(stft)
                            fig = px.imshow(
                                librosa.amplitude_to_db(spectrogram),
                                title="Spectrogram",
                                labels={'x': 'Time', 'y': 'Frequency', 'color': 'dB'},
                                aspect="auto"
                            )
                            st.plotly_chart(fig, use_container_width=True)

                            # ------------------------------------------------------
                            # MFCC Visualization
                            # ------------------------------------------------------
                            st.markdown("### 🎶 MFCC Features Over Time")
                            mfccs = librosa.feature.mfcc(y=audio_data, sr=sr, n_mfcc=13)
                            mfcc_df = pd.DataFrame(mfccs.T, columns=[f'MFCC_{i+1}' for i in range(13)])
                            fig = px.line(mfcc_df, title="MFCC Feature Dynamics")
                            st.plotly_chart(fig, use_container_width=True)

                            # ------------------------------------------------------
                            # Parkinson’s Prediction
                            # ------------------------------------------------------
                            model = model_loader.load_voice_model(model_type)
                            prediction, confidence = voice_processor.predict_parkinsons(features, model)

                            st.markdown("### 🎯 Parkinson’s Detection Results")
                            if prediction == 1:
                                st.error(f"⚠️ Parkinson’s Indicators Detected (Confidence: {confidence:.2f}%)")
                            else:
                                st.success(f"✅ No Parkinson’s Indicators Detected (Confidence: {confidence:.2f}%)")

            except Exception as e:
                st.error(f"Error processing audio file: {str(e)}")
            finally:
                os.unlink(tmp_path)

    # ------------------------------------------------------
    # Real-Time Recording Placeholder
    # ------------------------------------------------------
    elif analysis_mode == "Real-time Recording":
        st.warning("🎤 Real-time recording not supported in this environment. Use Upload instead.")

    # ------------------------------------------------------
    # Dataset Analysis
    # ------------------------------------------------------
    elif analysis_mode == "Dataset Analysis":
        st.markdown("### 📊 Dataset Analysis")
        voice_data = data_loader.load_voice_dataset()
        if voice_data is not None and not voice_data.empty:
            st.dataframe(voice_data.head(10), use_container_width=True)
        else:
            st.warning("No dataset found or empty dataset.")


# ------------------------------------------------------
# Run App
# ------------------------------------------------------
if __name__ == "__main__":
    main()
