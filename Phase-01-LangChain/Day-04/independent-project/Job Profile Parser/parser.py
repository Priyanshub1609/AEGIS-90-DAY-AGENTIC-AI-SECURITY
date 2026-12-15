
from langchain_google_genai import ChatGoogleGenerativeAI
from schemas import JobCandidate
from config import GOOGLE_API_KEY, MODEL_NAME, validate_config


def create_parser():
    validate_config()

    llm = ChatGoogleGenerativeAI(
        model=MODEL_NAME,
        google_api_key=GOOGLE_API_KEY,
        temperature=0
    )

    structured_llm = llm.with_structured_output(
        JobCandidate,
        method="json_schema"
    )

    return structured_llm


def parse_candidate_profile(prompt):

    parser = create_parser()

    result = parser.invoke(
        f"""
        Extract candidate information from this profile.
        If information is missing, use None or an empty list.
        
        Candidate Profile:
        {prompt}
        """
    )

    return result
