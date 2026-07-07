# Import APIRouter to create API routes
# Import HTTPException to return HTTP error responses
from fastapi import APIRouter, HTTPException

# Import logger to record application events
from src.logger import logger

# Import request and response models (Pydantic schemas)
from src.models import SymptomRequest, SymptomResponse

# Import function to clean and preprocess user symptoms
from src.preprocessing import preprocess_input

# Import function to build the prompt sent to the LLM
from src.prompt_builder import build_prompt

# Import function to communicate with the Groq API
from src.groq_client import get_llm_response

# Import function to format the LLM response
from src.postprocessing import format_response

# Import function to save assessment history
from src.history import save_assessment

# Create an API router
router = APIRouter()


# Create a POST endpoint at /predict
# Accepts SymptomRequest as input
# Returns SymptomResponse as output
@router.post("/predict", response_model=SymptomResponse)
def predict(request: SymptomRequest):

    # Print a separator in the terminal for each new request
    print("\n======================================")
    print("New Prediction Request Received")
    print("======================================")

    try:

        # ==============================
        # Step 1: Preprocess User Input
        # ==============================

        # Clean the symptoms by removing unnecessary spaces,
        # special characters, and converting text to a standard format
        cleaned_input = preprocess_input(request.symptoms)

        # Log the cleaned symptoms
        logger.info(f"Symptoms Received: {cleaned_input}")



        # ==============================
        # Step 2: Build Prompt
        # ==============================

        # Create a structured prompt for the Large Language Model
        prompt = build_prompt(cleaned_input)

        # Log successful prompt creation
        logger.info("Prompt Created Successfully")



        # ==============================
        # Step 3: Call Groq LLM
        # ==============================

        # Send the prompt to Groq's Llama model
        # Receive the AI-generated medical assessment
        llm_response = get_llm_response(prompt)

        # Log successful response generation
        logger.info("LLM Response Generated Successfully")



        # ==============================
        # Step 4: Format Response
        # ==============================

        # Convert the raw LLM output into the application's
        # final response format (assessment + disclaimer)
        final_response = format_response(llm_response)



        # ==============================
        # Step 5: Save Assessment History
        # ==============================

        # Save the user's symptoms and generated assessment
        # into the history JSON file
        save_assessment(
            symptoms=cleaned_input,
            assessment=final_response["assessment"]
        )

        # Log successful history save
        logger.info("Assessment Saved Successfully")



        # ==============================
        # Step 6: Return Response
        # ==============================

        # Log successful completion of the request
        logger.info("Assessment Returned Successfully")

        # Return the formatted response to the client
        return final_response



    # ==============================
    # Exception Handling
    # ==============================

    except Exception as e:

        # Log the error message
        logger.error(str(e))

        # Return HTTP 500 (Internal Server Error)
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )