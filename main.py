import streamlit as st
import os
from datetime import datetime
from facial_live import capture_facial_image
from audio_record import record_audio, is_audio_available
from motion_report import get_motion_details
from report_generator import generate_pdf_report

st.set_page_config(page_title="Parkinson's Detection System", page_icon="🧠", layout="wide")

def main():
    st.title("🧠 Parkinson's Detection System")
    st.write("Simple offline detection system with live recording capabilities")
    
    st.sidebar.header("Navigation")
    menu = st.sidebar.radio("Select Module", 
                           ["Home", "Facial Recording", "Audio Recording", "Motion Report", "Generate PDF Report"])
    
    if menu == "Home":
        show_home()
    elif menu == "Facial Recording":
        show_facial_recording()
    elif menu == "Audio Recording":
        show_audio_recording()
    elif menu == "Motion Report":
        show_motion_report()
    elif menu == "Generate PDF Report":
        show_pdf_generator()

def show_home():
    st.header("Welcome to Parkinson's Detection System")
    st.write("""
    ### Available Modules:
    
    1. **Facial Recording** - Capture live video from your camera
    2. **Audio Recording** - Record audio from your microphone
    3. **Motion Report** - Enter motion detection details manually
    4. **Generate PDF Report** - Create downloadable PDF report
    
    ### How to Use:
    - Select a module from the sidebar
    - Follow the instructions for each module
    - Generate a PDF report at the end
    
    ### System Requirements:
    - Webcam for facial recording
    - Microphone for audio recording
    - Works completely offline
    """)
    
    if not is_audio_available():
        st.warning("⚠️ Audio recording is not available in this environment. Install PortAudio locally for full functionality.")

def show_facial_recording():
    st.header("📹 Facial Recording")
    
    if 'facial_image_path' not in st.session_state:
        st.session_state.facial_image_path = None
    
    st.write("Capture a snapshot from your webcam for facial analysis")
    
    if st.button("Capture Image from Camera"):
        with st.spinner("Accessing camera..."):
            image_path = capture_facial_image()
            if image_path:
                st.session_state.facial_image_path = image_path
                st.success(f"Image captured successfully: {image_path}")
                st.image(image_path, caption="Captured Image", width=400)
            else:
                st.error("Failed to capture image. Make sure your camera is connected.")
    
    if st.session_state.facial_image_path:
        st.image(st.session_state.facial_image_path, caption="Current Captured Image", width=400)

def show_audio_recording():
    st.header("🎤 Audio Recording")
    
    if not is_audio_available():
        st.error("⚠️ Audio recording is not available in this cloud environment.")
        st.info("To use audio recording, download this project and run it locally on your computer with PortAudio installed.")
        st.write("""
        **For local use:**
        1. Install PortAudio: `sudo apt-get install portaudio19-dev` (Linux) or `brew install portaudio` (Mac)
        2. Install Python dependencies: `pip install -r requirements.txt`
        3. Run: `streamlit run main.py`
        """)
        return
    
    if 'audio_file_path' not in st.session_state:
        st.session_state.audio_file_path = None
    
    st.write("Record audio from your microphone")
    
    duration = st.slider("Recording Duration (seconds)", 1, 30, 5)
    
    if st.button("Start Recording"):
        with st.spinner(f"Recording for {duration} seconds..."):
            audio_path = record_audio(duration)
            if audio_path:
                st.session_state.audio_file_path = audio_path
                st.success(f"Audio recorded successfully: {audio_path}")
                st.audio(audio_path)
            else:
                st.error("Failed to record audio. Make sure your microphone is connected.")
    
    if st.session_state.audio_file_path:
        st.audio(st.session_state.audio_file_path)
        st.info(f"Current audio file: {st.session_state.audio_file_path}")

def show_motion_report():
    st.header("🏃 Motion Report")
    
    if 'motion_data' not in st.session_state:
        st.session_state.motion_data = {}
    
    st.write("Enter motion detection details manually")
    
    with st.form("motion_form"):
        tremor_level = st.selectbox("Tremor Level", ["None", "Mild", "Moderate", "Severe"])
        bradykinesia = st.selectbox("Bradykinesia (Slowness of Movement)", ["None", "Mild", "Moderate", "Severe"])
        rigidity = st.selectbox("Rigidity (Muscle Stiffness)", ["None", "Mild", "Moderate", "Severe"])
        postural_instability = st.selectbox("Postural Instability", ["None", "Mild", "Moderate", "Severe"])
        gait_issues = st.selectbox("Gait Issues", ["None", "Mild", "Moderate", "Severe"])
        
        additional_notes = st.text_area("Additional Notes", "")
        
        submitted = st.form_submit_button("Save Motion Report")
        
        if submitted:
            st.session_state.motion_data = get_motion_details(
                tremor_level, bradykinesia, rigidity, 
                postural_instability, gait_issues, additional_notes
            )
            st.success("Motion report saved successfully!")
    
    if st.session_state.motion_data:
        st.subheader("Current Motion Report:")
        for key, value in st.session_state.motion_data.items():
            st.write(f"**{key}:** {value}")

def show_pdf_generator():
    st.header("📄 Generate PDF Report")
    
    st.write("Create a downloadable PDF report with all collected data")
    
    with st.form("user_details_form"):
        st.subheader("User Details")
        patient_name = st.text_input("Patient Name", "")
        patient_age = st.number_input("Age", min_value=0, max_value=120, value=50)
        patient_gender = st.selectbox("Gender", ["Male", "Female", "Other"])
        doctor_name = st.text_input("Doctor/Clinician Name", "")
        
        generate_btn = st.form_submit_button("Generate PDF Report")
        
        if generate_btn:
            if not patient_name:
                st.error("Please enter patient name")
            else:
                facial_path = st.session_state.get('facial_image_path', None)
                audio_path = st.session_state.get('audio_file_path', None)
                motion_data = st.session_state.get('motion_data', {})
                
                user_details = {
                    'name': patient_name,
                    'age': patient_age,
                    'gender': patient_gender,
                    'doctor': doctor_name,
                    'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                }
                
                pdf_path = generate_pdf_report(user_details, facial_path, audio_path, motion_data)
                
                if pdf_path and os.path.exists(pdf_path):
                    st.success("PDF Report generated successfully!")
                    
                    with open(pdf_path, "rb") as pdf_file:
                        st.download_button(
                            label="📥 Download PDF Report",
                            data=pdf_file,
                            file_name=os.path.basename(pdf_path),
                            mime="application/pdf"
                        )
                else:
                    st.error("Failed to generate PDF report")

if __name__ == "__main__":
    main()
