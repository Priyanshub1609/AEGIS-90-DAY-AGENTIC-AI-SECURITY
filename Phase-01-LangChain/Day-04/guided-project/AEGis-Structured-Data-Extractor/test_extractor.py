from llm_engine import extract_candidate_profile

sample_text = """
Rahul Sharma is a Data Analyst with 2 years of experience.
He knows Python, SQL and Power BI.
His expected salary is 6 LPA.
"""

result = extract_candidate_profile(sample_text)

print(result)
print(result.model_dump_json(indent=2))