import requests
import csv
import json
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
import faiss
from langchain_community.docstore.in_memory import InMemoryDocstore
from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document


def create_documents():
    documents = []
    with open("./doc/yc_dataset.csv", mode='r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            num_employees = 0
            if row["num_employees"] == "" or row["num_employees"] == " ":
                num_employees = 0
            else:
                num_employees = int(float(row["num_employees"]))

            doc = Document(
                    page_content=f"""
                        company_name: {row['company_name'].strip()}
                        description: {row['description'].strip() if row["description"] 
                                      else 'No description found'}
                        """,
                    metadata={
                        "status": row["status"].strip() if row["status"] else "",
                        "location": row["location"].strip() if row["location"] else "",
                        "industry": row["industry"].strip() if row["industry"] else "",
                        "sector": row["sector"].strip() if row["sector"] else "",
                        "num_employees": num_employees
                    }
                )
            
            documents.append(doc)
    
    return documents

def embedding_and_vectors():
    embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-mpnet-base-v2")
    embedding_dim = len(embeddings.embed_query("hello world"))
    index = faiss.IndexFlatL2(embedding_dim)
    vector_store = FAISS(
        embedding_function=embeddings,
        index=index,
        docstore=InMemoryDocstore(),
        index_to_docstore_id={},
    )

    return vector_store

def llm_call(query):
    with open("prompt.md", "r") as f:
        prompt = f.read()
    prompt = prompt.replace("{query}", query)
   

    response = requests.post(
        "https://apifreellm.com/api/v1/chat",
        headers={
            "Content-Type": "application/json",
            "Authorization": "Bearer apf_rzymn34brduxths7b1x1yd3v"
        },
        json={
            "message": prompt
        }
    )

    if response.status_code != 200:
        raise Exception(f"LLM call failed: {response.text}")

    return response


def jsonify_llm(response):
    llm_metadata_extraction = response.json()['response']
    if llm_metadata_extraction.startswith("```json"):
        llm_metadata_extraction = llm_metadata_extraction.replace("```json","")
    if llm_metadata_extraction.endswith("```"):
       llm_metadata_extraction = llm_metadata_extraction.replace("```","")
    try:
        llm_metadata_extraction = json.loads(llm_metadata_extraction)
        return llm_metadata_extraction
    except json.JSONDecodeError:
        print("Failed to parse JSON from LLM output")
        return {}


def search(vector_store, query, k:None):
    result = vector_store.similarity_search(
        query=query,
        k=k,
    )

    return result



def filter_result(similar_results, metadata_filters):
    filtered_results = []
    for data in similar_results:
        keep = True
    
        for key,value in metadata_filters.items():
            meta_value = data.metadata.get(key)
            if isinstance(value, str):
                meta_value = meta_value.replace('\xa0', ' ').strip()
                if meta_value is None or value.lower() not in meta_value.lower():
                    keep = False
                    break
            else:
                if meta_value is None or meta_value != value:
                    keep = False
                    break

        if keep:
            filtered_results.append(data)
    
    return filtered_results


def run_pipeline():

    documents = create_documents()

    text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=2000, chunk_overlap=400, add_start_index=True
    )
    yc_data_splits = text_splitter.split_documents(documents)

    
    vector_store = embedding_and_vectors()
    vector_store.add_documents(documents=yc_data_splits)
    #query = "Fintech companies in london that are active"
    #query = "female led startups"
    query = "African startups"

    response = jsonify_llm(llm_call(query))
    print(response)

    metadata_filters = {}
    for key, value in response.items():
        if value:
            metadata_filters[key] = value

    similar_results = search(vector_store, query, 12)

    filtered_data = filter_result(similar_results, metadata_filters)

    print(filtered_data[0])
    

    


    
   
if __name__ == "__main__":
    run_pipeline()

