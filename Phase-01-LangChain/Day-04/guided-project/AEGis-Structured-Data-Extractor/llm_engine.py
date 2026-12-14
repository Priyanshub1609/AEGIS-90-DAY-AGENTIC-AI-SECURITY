
from langchain_google_genai import ChatGoogleGenerativeAI

from config import GOOGLE_API_KEY, MODEL_NAME, validate_config
from schemas import CandidateProfile


def create_extractor():

    validate_config()

    llm = ChatGoogleGenerativeAI(
        model=MODEL_NAME,
        google_api_key=GOOGLE_API_KEY,
        temperature=0
    )

    structured_llm = llm.with_structured_output(
        CandidateProfile,
        method="json_schema"
    )

    return structured_llm


def extract_candidate_profile(text):

    extractor = create_extractor()

    result = extractor.invoke(
        f"Extract candidate information from this text:\n{text}"
    )

    return result
