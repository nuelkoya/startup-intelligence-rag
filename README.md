# YC Dataset Search (RAG + Metadata Filtering)
<img width="1536" height="1024" alt="ChatGPT Image Apr 1, 2026, 09_18_41 PM" src="https://github.com/user-attachments/assets/6c472647-36b6-4cb5-a9a6-ea704d9be973" />


## Overview

This project implements a **Retrieval-Augmented Generation (RAG)** system combined with **metadata filtering** to search across a Y Combinator (YC) startup dataset.

Rather than relying solely on semantic similarity, this system enhances search accuracy by:

* Retrieving relevant companies using **vector embeddings (FAISS)**
* Using an LLM to **extract structured intent** from natural language queries
* Applying **metadata filters** (e.g., location, industry, status) to refine results

The result is a hybrid search pipeline that balances:

* **Recall (semantic search)**
* **Precision (structured filtering)**

---

## Key Features

* CSV-based YC dataset ingestion
* LLM powered query parsing using **apifreellm**
* Vector search with **HuggingFace embeddings + FAISS**
* Metadata filtering for precise results
* Modular pipeline (clean, extensible functions)

---

## How It Works

### 1. Document Creation

* Reads startup data from CSV
* Converts each row into a structured `Document`:

  * `page_content` → used for embeddings
  * `metadata` → used for filtering

---

### 2. Embeddings + Vector Store

* Uses: `sentence-transformers/all-mpnet-base-v2`
* Stores vectors in **FAISS** for fast similarity search

---

### 3. Query Understanding (LLM)

A user query is passed into a prompt (`prompt.md`) and sent to an LLM via **apifreellm**.

The LLM extracts structured fields such as:

* `status`
* `location`
* `industry`
* `sector`
* `num_employees`

**Example:**

```id="ex1"
Query: "Active fintech startups in London"

LLM Output:
{
  "status": "active",
  "location": "London",
  "industry": "Fintech",
  "sector": null,
  "num_employees": null
}
```

---

### 4. Retrieval + Filtering

1. Retrieve top-K similar companies using embeddings
2. Apply metadata filters from LLM output
3. Return refined results

This hybrid approach significantly improves relevance compared to pure semantic search.

---

## Example Queries

* "Fintech companies in London that are active"
* "African startups"
* "AI startups with 50 employees"
* "Female-led fintech startups in London"

---

## 🏗️ Project Structure

```id="struct"
.
├── main.py                  # Main pipeline
├── prompt.md                # LLM prompt template
├── doc/
│   └── yc_dataset.csv       # Input dataset
├── requirements.txt
└── README.md
```

---

## ⚙️ Setup

### 1. Clone the Repository

```id="clone"
git clone https://github.com/nuelkoya/yc-rag-search.git
cd yc-rag-search
```

---

### 2. Install Dependencies

```id="install"
pip install -r requirements.txt
```

---

### 3. Configure LLM API (apifreellm)

This project uses **apifreellm** for LLM calls.

Update your API key in `main.py`:

```python id="api"
headers={
    "Content-Type": "application/json",
    "Authorization": "Bearer YOUR_API_KEY"
}
```

---

### 🔁 Switching LLM Providers

You can easily replace **apifreellm** with:

* OpenAI
* Anthropic
* Azure OpenAI
* Any REST-based LLM API

Just update the `llm_call()` function — the rest of the pipeline remains unchanged.

---

## ▶️ Running the Project

```id="run"
python main.py
```

You can modify the query inside `run_pipeline()`:

```python id="query"
query = "Fintech companies in London that are active"
```

---

## Notes

* This project uses a **sample YC dataset** for demonstration
* LLM output is parsed into structured JSON
* Some queries rely on **semantic reasoning**, not just exact matches
* Designed as a **portfolio project** to showcase real-world AI system design


---

## Key Insight

This project demonstrates that:

> Combining **LLMs (reasoning)** + **vector search (recall)** + **metadata filtering (precision)**
> creates significantly more effective search systems than using any single approach alone.

---
