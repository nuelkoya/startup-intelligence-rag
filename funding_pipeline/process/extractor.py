import json
import requests
from google import genai
from models.models import FundingEvent

API_KEY = ""



def make_prompt(articles):
    """
    Generate a structured extraction prompt for multiple articles.
    articles: list of article texts
    """

    # Join multiple articles with separator ---
    article_text = "\n\n---\n\n".join(articles)

    prompt = (f"""
        You are an expert data extractor for startup funding information.
        Extract funding details from the following articles. For each funding event, 
        Return **strict JSON ONLY**. Each funding event should be a flat object with fields:
        company_name, investors, funding_series, funding_amount, valuation, source_url, location,
        industry, sector, description, funding_date, company_website, num_employees, status
        Do NOT nest the fields under another key.

        1. Funding event info:
        - company_name
        - investors (list)
        - funding_series
        - funding_amount
        - valuation
        - source_url

        2. Company metadata (if available in the article or publicly known):
        - location
        - industry
        - sector
        - description
        - funding_date
        - company_website
        - num_employees
        - status # active, acquired, closed, 
    

        If a field is missing, use null.

        Each article is separated by --- and corresponds to a single source_url.

        Articles: {article_text}
        """)

    return prompt
    

def extract_batch(batch_links, batch_text):
    prompt = make_prompt(batch_text)

    response = requests.post(
        "https://apifreellm.com/api/v1/chat",
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {API_KEY}"
        },
        json={
            "message": prompt
        }
    )

    resp_json = response.json()
    if not resp_json.get("success"):
        print("LLM request failed:", resp_json.get("error"))
        return []

    llm_output = resp_json.get("response", "").strip()
    if not llm_output:
        print("LLM request is empty")
        return []

    if llm_output.startswith("```") and llm_output.endswith("```"):
        llm_output = "\n".join(llm_output.split("\n")[1:-1])

    batch_events = []
    try:
        raw_events = json.loads(llm_output)
        # raw_events may be shorter than batch_links
        for idx, link in enumerate(batch_links):
            try:
                # use corresponding LLM output if available, else placeholder
                data = raw_events[idx] if idx < len(raw_events) else {}
                data["source_url"] = link
                batch_events.append(FundingEvent(**data))
            except Exception as e:
                print(f"Failed to parse FundingEvent for {link}: {e}")
                batch_events.append(FundingEvent(source_url=link))
    except json.JSONDecodeError as e:
        print("Failed to parse JSON from LLM response:", e)
        print("LLM output was:", llm_output)
        batch_events = [FundingEvent(source_url=link) for link in batch_links]

    print(batch_events)
    return batch_events