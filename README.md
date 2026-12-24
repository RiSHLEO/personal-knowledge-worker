# Personal Knowledge Assistant

A RAG chatbot that answers questions about my background, skills and projects, using my CV and project write-ups as its knowledge base. It goes beyond basic RAG with LLM-written chunks, query rewriting, LLM re-ranking and an evaluation harness that scores both retrieval and answers.

---

## How It Works

**Ingestion** (`ingest.py`)
1. Loads every Markdown file in `knowledge-base/` (my CV and project write-ups)
2. Asks `gpt-6-luna` to split each document into overlapping chunks, returning a headline, a summary and the original text for each chunk as structured output (Pydantic)
3. Embeds the chunks with `text-embedding-3-large` and stores them in ChromaDB

**Answering** (`answer.py`)
1. Rewrites the question into a short, specific search query
2. Retrieves 20 chunks for the original question and 20 for the rewritten one, then merges them
3. Re-ranks the merged chunks with an LLM and keeps the top 10
4. Generates the answer with `gpt-oss-120b` on Groq, grounded in those chunks

**Chat UI** (`app.py`) is a Gradio chat interface that lists the source files used for every answer.

---

## Evaluation

`eval.py` runs the test questions in `tests.jsonl` and scores two things:

- **Retrieval:** Mean Reciprocal Rank and keyword coverage, checking whether expected keywords appear in the retrieved chunks (deterministic, no LLM)
- **Answers:** an LLM judge compares each answer with a reference answer and scores accuracy, completeness and relevance from 1 to 5

The test set mixes direct-fact questions with questions that need information from more than one document.

---

## Technical Stack

- **LLMs:** gpt-6-luna (chunking, re-ranking, judging), gpt-oss-120b on Groq (query rewriting, answers), called through LiteLLM
- **Embeddings:** OpenAI text-embedding-3-large
- **Vector Database:** ChromaDB
- **Structured outputs:** Pydantic
- **Retries:** tenacity, for rate limits
- **Frontend:** Gradio

---

## How to Run Locally

```bash
git clone https://github.com/RiSHLEO/personal-knowledge-worker
cd personal-knowledge-worker
pip install -r requirements.txt
```

Create a `.env` file:

```
OPENAI_API_KEY=your-key-here
GROQ_API_KEY=your-key-here
```

Build the vector store, then start the chat app:

```bash
python ingest.py
python app.py
```

Run the evaluation:

```bash
python eval.py
```

---

## Project Structure

```
knowledge-base/   Markdown source documents (cv/, projects/)
ingest.py         LLM chunking, embedding and ChromaDB storage
answer.py         Query rewriting, retrieval, re-ranking and answer generation
app.py            Gradio chat interface
eval.py           Retrieval and answer evaluation
tests.jsonl       Test questions with keywords and reference answers
```

---

### Results (12 questions, 18 chunks)

| Metric | Score |
|---|---|
| Mean Reciprocal Rank | 0.93 |
| Keyword coverage | 100% |
| Accuracy | 4.00/5 |
| Completeness | 5.00/5 |
| Relevance | 3.92/5 |

Retrieval found every expected keyword. Some answers lost points for adding details that were not in the reference answer. The knowledge base is small, so more documents would be needed for a harder retrieval test.

## Credits

The LLM chunking, re-ranking and evaluation approach comes from Ed Donner's LLM Engineering course. I applied it to my own documents and test questions.
