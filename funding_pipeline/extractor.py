import json
from google import genai
from models import FundingEvent
client = genai.Client(api_key="")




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
        return **strict JSON ONLY** with these fields:

        - company_name
        - investors (list)
        - funding_series
        - funding_amount
        - valuation
        - source_url 

        If a field is missing, use null.

        Each article is separated by --- and corresponds to a single source_url.

        Articles: {article_text}
        """)

    return prompt
    

def extract_batch(batch_links, batch_text):
    prompt = make_prompt(batch_text)
    response = client.models.generate_content(
        model="gemini-3-flash-preview", contents=prompt
    )
    
    try:
        raw_events = json.loads(response.text)
    except json.JSONDecodeError:
        print("Failed to parse JSON from LLM response")
        raw_events = []

    batch_events = []
    for idx, item in enumerate(raw_events):
        try:
            item["source_url"] = batch_links[idx]
            batch_events.append(FundingEvent(**item))
        except Exception as e:
            print(f"Failed to parse funding event: {batch_links[idx]} -> {e}")

    return batch_events