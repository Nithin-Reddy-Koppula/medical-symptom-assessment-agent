"""
=========================================================
File Name : streamlit_app.py

Purpose
-------
This file creates the frontend of the Medical Symptom
Assessment Agent using Streamlit.

Responsibilities
----------------
1. Display the user interface.
2. Collect symptoms from the user.
3. Send symptoms to FastAPI.
4. Display the AI-generated assessment.
=========================================================
"""

# --------------------------------------------------------
# Import Streamlit
# --------------------------------------------------------
# Streamlit is used to build interactive web applications.
import streamlit as st

# --------------------------------------------------------
# Import Requests
# --------------------------------------------------------
# Requests is used to send HTTP requests to FastAPI.
import requests

# ========================================================
# Page Configuration
# ========================================================

st.set_page_config(

    page_title="Medical Symptom Assessment Agent",

    page_icon="🏥",

    layout="centered"
)

# ========================================================
# Sidebar
# ========================================================

with st.sidebar:

    st.title("🏥 Medical AI")

    st.markdown("---")

    st.subheader("About")

    st.write("""
This application uses:

• FastAPI

• Groq LLM

• Prompt Engineering

• Streamlit
""")

    st.markdown("---")

    st.subheader("Instructions")

    st.write("""
1. Enter your symptoms.

2. Click Assess Symptoms.

3. Wait for the AI response.

4. Consult a doctor if symptoms are severe.
""")

    st.markdown("---")

    st.warning(
        "This application is for educational purposes only."
    )

# ========================================================
# Main Page
# ========================================================

st.title("🏥 Medical Symptom Assessment Agent")

st.write(
    "AI-powered symptom assessment using Groq."
)

st.info(
    "Example: Fever, Dry Cough, Headache"
)

# ========================================================
# Text Area
# ========================================================

symptoms = st.text_area(

    label="Enter your symptoms",

    placeholder="Example: I have fever, headache and dry cough.",

    height=180
)

# ========================================================
# FastAPI URL
# ========================================================

API_URL = "http://127.0.0.1:8000/predict"

# ========================================================
# Button
# ========================================================

if st.button("🩺 Assess Symptoms"):

    # Check whether the user entered symptoms
    if symptoms.strip() == "":

        st.warning(
            "Please enter your symptoms."
        )

    else:

        try:

            # Show loading animation
            with st.spinner(
                "Analyzing symptoms..."
            ):

                # Send POST request to FastAPI
                response = requests.post(

                API_URL,

                    json={
                        "symptoms": symptoms
                    }
                )

            # If API call is successful
            if response.status_code == 200:

                # Convert JSON response to Python dictionary
                result = response.json()

                st.success(
                    "Assessment Completed Successfully"
                )

                st.markdown("---")

                st.subheader(
                    "📋 Medical Assessment"
                )

                # Display assessment
                st.markdown(
                    result["assessment"]
                )

                st.markdown("---")

                # Display disclaimer
                st.warning(
                    result["disclaimer"]
                )

            else:

                st.error(
                    f"API Error : {response.status_code}"
                )

        except requests.exceptions.ConnectionError:

            st.error(
                "Cannot connect to FastAPI.\n\n"
                "Please start the backend server."
            )

        except Exception as e:

            st.error(str(e))