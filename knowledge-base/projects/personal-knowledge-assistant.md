# Personal Knowledge Assistant (RAG Chatbot)

A chatbot that answers questions about Rishabh's background, skills and projects. Its knowledge base is a small set of Markdown files: his CV and one write-up for each project. It lists the source files behind every answer.

## Why RAG

A language model does not know anything about Rishabh. RAG (Retrieval Augmented Generation) finds the relevant parts of his documents first, then gives them to the model along with the question, so the answer is based on real text.

## How the documents are prepared

`ingest.py` asks an LLM to split each document into overlapping chunks. For every chunk the LLM returns a headline, a short summary and the original text. Pydantic defines that structure, so the reply can be read reliably. The headline and summary help a chunk match the words people use in questions.

Each chunk is turned into an embedding with OpenAI's text-embedding-3-large and stored in ChromaDB, a vector database.

## How a question is answered

1. Query rewriting: an LLM turns the question into a short, specific search query.
2. Retrieval: ChromaDB returns 20 chunks for the original question and 20 for the rewritten one. The two lists are merged and duplicates are removed.
3. Re-ranking: an LLM orders the merged chunks by relevance, and the top 10 are kept.
4. Answering: gpt-oss-120b, running on Groq, writes the answer from those 10 chunks.

## How it is evaluated

`eval.py` runs a fixed set of test questions and scores two things separately:

- Retrieval, without an LLM: Mean Reciprocal Rank (how high up the first chunk with an expected keyword appears) and keyword coverage (how many expected keywords were found at all).
- Answers, with an LLM as a judge: accuracy, completeness and relevance from 1 to 5, compared with a reference answer.

Scoring them separately shows whether a bad answer came from finding the wrong text or from writing the wrong thing.

## Tools

Python, OpenAI API, LiteLLM, Groq, ChromaDB, Pydantic, tenacity and Gradio. GPT-6 Luna does the chunking, re-ranking and judging.
