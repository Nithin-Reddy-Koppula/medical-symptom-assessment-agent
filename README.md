# 🏥 Medical Symptom Assessment Agent

## 📌 Project Overview

The **Medical Symptom Assessment Agent** is an AI-powered web application that analyzes user-provided symptoms and generates an educational medical assessment using a **Large Language Model (LLM)**.

The project demonstrates the complete workflow of a modern Generative AI application, including user interaction, API development, prompt engineering, LLM integration, preprocessing, postprocessing, logging, and assessment history.

> **Disclaimer:** This application is intended for educational purposes only and does not replace professional medical advice.

---

# 🚀 Technologies Used

| Technology             | Why it is Used                                                                                      |
| ---------------------- | --------------------------------------------------------------------------------------------------- |
| **Python**             | Primary programming language used to build the application.                                         |
| **FastAPI**            | Creates REST APIs that receive user requests and return AI-generated responses.                     |
| **Streamlit**          | Builds a simple and interactive web interface for users without requiring HTML, CSS, or JavaScript. |
| **Groq API**           | Provides fast access to hosted Large Language Models (LLMs).                                        |
| **Llama 3.3 70B**      | Generates medical assessments based on user symptoms.                                               |
| **Prompt Engineering** | Structures prompts so the LLM produces consistent, accurate, and well-formatted responses.          |
| **Pydantic**           | Validates incoming request data and outgoing API responses.                                         |
| **Requests**           | Allows Streamlit to communicate with the FastAPI backend using HTTP requests.                       |
| **Python-dotenv**      | Securely loads the Groq API key from the `.env` file.                                               |
| **Logging**            | Records application events and errors for debugging and monitoring.                                 |
| **JSON**               | Stores assessment history in a structured format.                                                   |

---

# ✨ Features

* AI-powered symptom assessment
* Prompt engineering
* FastAPI REST API
* Streamlit user interface
* Input preprocessing
* Output postprocessing
* Logging
* Assessment history
* Modular project architecture
* Medical disclaimer

---

# 🏗 System Architecture

```text
                    User
                      │
                      ▼
              Streamlit UI
      (Collects user symptoms)
                      │
             HTTP POST Request
                      │
                      ▼
                 FastAPI API
        (Receives user request)
                      │
                      ▼
                 routes.py
      (Controls application flow)
                      │
      ┌───────────────┼───────────────┐
      ▼               ▼               ▼
Preprocessing   Prompt Builder   Groq Client
(Cleans Input) (Creates Prompt) (Calls Groq API)
                                        │
                                        ▼
                                 Groq API
                           (Hosts the LLM)
                                        │
                                        ▼
                                 Llama 3.3 70B
                         (Generates assessment)
                                        │
                                        ▼
                                Postprocessing
                         (Formats final response)
                                        │
                                        ▼
                                JSON Response
                                        │
                                        ▼
                                 Streamlit UI
                           (Displays assessment)
```

---

# 🔄 Application Flow

```text
User enters symptoms
        │
        ▼
Streamlit UI
(Collects input)
        │
        ▼
FastAPI (/predict)
(Receives request)
        │
        ▼
Preprocessing
(Cleans user input)
        │
        ▼
Prompt Builder
(Creates LLM prompt)
        │
        ▼
Groq LLM
(Generates assessment)
        │
        ▼
Postprocessing
(Adds disclaimer & formats output)
        │
        ▼
Assessment History
(Saves response to JSON)
        │
        ▼
JSON Response
(Returned to frontend)
        │
        ▼
Streamlit UI
(Displays assessment)
```

---

# 📁 Project Structure

```text
medical-symptom-assessment-agent
│
├── app.py
│     Starts the FastAPI application.
│
├── streamlit_app.py
│     Creates the Streamlit user interface.
│
├── README.md
│     Project documentation.
│
├── requirements.txt
│     Lists all required Python packages.
│
├── .env
│     Stores the Groq API key securely.
│
├── prompts
│     │
│     └── medical_system_prompt.txt
│            Contains the system prompt used by the LLM.
│
├── history
│     │
│     └── assessments.json
│            Stores previous assessments.
│
├── logs
│     │
│     └── application.log
│            Stores application logs.
│
└── src
      │
      ├── routes.py
      │      Controls the API workflow.
      │
      ├── models.py
      │      Defines request and response schemas.
      │
      ├── preprocessing.py
      │      Cleans and prepares user symptoms.
      │
      ├── prompt_builder.py
      │      Builds the prompt for the LLM.
      │
      ├── groq_client.py
      │      Sends prompts to the Groq API.
      │
      ├── postprocessing.py
      │      Formats the LLM response and adds the disclaimer.
      │
      ├── history.py
      │      Saves assessment history.
      │
      └── logger.py
             Configures application logging.
```

---

# ⚙ Installation

### 1. Clone the repository

```bash
git clone <repository-url>
```

### 2. Navigate to the project

```bash
cd medical-symptom-assessment-agent
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Create a `.env` file

```text
GROQ_API_KEY=your_api_key
```

---

# ▶ Running the Application

### Start the FastAPI Backend

```bash
python -m uvicorn app:app --reload
```

**Purpose:** Starts the backend API that processes user requests and communicates with the Groq LLM.

---

### Start the Streamlit Frontend

```bash
streamlit run streamlit_app.py
```

**Purpose:** Launches the web interface where users can enter symptoms and view the AI-generated assessment.

---

# 📊 End-to-End Workflow

```text
User
 │
 ▼
Streamlit UI
 │
 ▼
FastAPI
 │
 ▼
Input Validation
 │
 ▼
Preprocessing
 │
 ▼
Prompt Builder
 │
 ▼
Groq API
 │
 ▼
Llama 3.3 70B
 │
 ▼
Postprocessing
 │
 ▼
Assessment History
 │
 ▼
Logging
 │
 ▼
JSON Response
 │
 ▼
Streamlit UI
 │
 ▼
User
```

---

# 🔮 Future Improvements

* Retrieval-Augmented Generation (RAG)
* Vector Database (ChromaDB or FAISS)
* Medical Knowledge Base
* User Authentication
* Chat History
* Docker Support
* Cloud Deployment (AWS/Azure/GCP)
* Unit Testing
* CI/CD Pipeline

---

# 👨‍💻 Author

**Nithin Reddy**

AI Ops Trainee 
