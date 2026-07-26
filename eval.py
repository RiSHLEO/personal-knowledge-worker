import json
import math
from pathlib import Path
from pydantic import BaseModel, Field
from litellm import completion
from dotenv import load_dotenv

# Import the pieces you already built
from answer import fetch_context, answer_question

load_dotenv(override=True)

JUDGE_MODEL = "openai/gpt-4.1-nano"
TEST_FILE = str(Path(__file__).parent / "tests.jsonl")

# ============ DATA MODELS ============

class TestQuestion(BaseModel):
    """A test question with expected keywords and reference answer."""

    question: str = Field(description="The question to ask the RAG system")
    keywords: list[str] = Field(description="Keywords that must appear in retrieved context")
    reference_answer: str = Field(description="The reference answer for this question")
    category: str = Field(description="Question category (e.g., direct_fact, spanning)")


class RetrievalEval(BaseModel):
    """Evaluation metrics for retrieval performance."""

    mrr: float = Field(description="Mean Reciprocal Rank - average across all keywords")
    keywords_found: int = Field(description="Number of keywords found in retrieved chunks")
    total_keywords: int = Field(description="Total number of keywords to find")
    keyword_coverage: float = Field(description="Percentage of keywords found")


class AnswerEval(BaseModel):
    """LLM-as-a-judge evaluation of answer quality."""

    feedback: str = Field(description="Concise feedback comparing the answer to the reference answer")
    accuracy: float = Field(description="1 (wrong) to 5 (perfectly accurate). Only 5 if fully correct.")
    completeness: float = Field(description="1 (missing key info) to 5 (all reference info included)")
    relevance: float = Field(description="1 (off-topic) to 5 (directly answers, no extra noise)")


# ============ LOAD TEST SET ============

def load_tests() -> list[TestQuestion]:
    """Load test questions from the JSONL file."""
    tests = []
    with open(TEST_FILE, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            data = json.loads(line)
            tests.append(TestQuestion(**data))
    return tests


# ============ RETRIEVAL EVALUATION (no LLM, deterministic) ============

def calculate_mrr(keyword: str, retrieved_chunks: list) -> float:
    """Reciprocal rank for a single keyword - 1/rank if found, 0 if not (case-insensitive)."""
    keyword_lower = keyword.lower()
    for rank, chunk in enumerate(retrieved_chunks, start=1):
        if keyword_lower in chunk.page_content.lower():
            return 1.0 / rank
    return 0.0


def evaluate_retrieval(test: TestQuestion) -> RetrievalEval:
    """Evaluate retrieval quality for a single test question."""
    retrieved_chunks = fetch_context(test.question)

    mrr_scores = [calculate_mrr(keyword, retrieved_chunks) for keyword in test.keywords]
    avg_mrr = sum(mrr_scores) / len(mrr_scores) if mrr_scores else 0.0

    keywords_found = sum(1 for score in mrr_scores if score > 0)
    total_keywords = len(test.keywords)
    keyword_coverage = (keywords_found / total_keywords * 100) if total_keywords > 0 else 0.0

    return RetrievalEval(
        mrr=avg_mrr,
        keywords_found=keywords_found,
        total_keywords=total_keywords,
        keyword_coverage=keyword_coverage,
    )


# ============ ANSWER EVALUATION (LLM-as-judge) ============

def evaluate_answer(test: TestQuestion) -> tuple[AnswerEval, str]:
    """Evaluate answer quality using LLM-as-a-judge. Returns (evaluation, generated_answer)."""
    generated_answer, _ = answer_question(test.question)

    judge_messages = [
        {
            "role": "system",
            "content": "You are an expert evaluator assessing the quality of answers. "
                       "Compare the generated answer to the reference answer. "
                       "Only give 5/5 scores for genuinely perfect answers.",
        },
        {
            "role": "user",
            "content": f"""Question:
{test.question}

Generated Answer:
{generated_answer}

Reference Answer:
{test.reference_answer}

Evaluate the generated answer on three dimensions:
1. Accuracy: how factually correct is it compared to the reference answer? If wrong, accuracy must be 1.
2. Completeness: does it cover everything the reference answer covers?
3. Relevance: does it directly answer the specific question, without unnecessary extra information?

Give concise feedback and a score from 1 (very poor) to 5 (ideal) for each dimension.""",
        },
    ]

    response = completion(model=JUDGE_MODEL, messages=judge_messages, response_format=AnswerEval)
    answer_eval = AnswerEval.model_validate_json(response.choices[0].message.content)

    return answer_eval, generated_answer


# ============ RUN FULL EVALUATION ============

def run_evaluation():
    tests = load_tests()
    print(f"Running evaluation on {len(tests)} test questions...\n")

    all_mrr = []
    all_coverage = []
    all_accuracy = []
    all_completeness = []
    all_relevance = []

    for i, test in enumerate(tests, start=1):
        print(f"{'=' * 70}")
        print(f"Test {i}/{len(tests)}: {test.question}")
        print(f"{'=' * 70}")

        # Retrieval
        retrieval_result = evaluate_retrieval(test)
        print(f"  Retrieval  -> MRR: {retrieval_result.mrr:.2f} | "
              f"Keyword coverage: {retrieval_result.keyword_coverage:.0f}% "
              f"({retrieval_result.keywords_found}/{retrieval_result.total_keywords})")

        # Answer quality
        answer_result, generated_answer = evaluate_answer(test)
        print(f"  Answer     -> Accuracy: {answer_result.accuracy}/5 | "
              f"Completeness: {answer_result.completeness}/5 | "
              f"Relevance: {answer_result.relevance}/5")
        print(f"  Feedback   -> {answer_result.feedback}")
        print()

        all_mrr.append(retrieval_result.mrr)
        all_coverage.append(retrieval_result.keyword_coverage)
        all_accuracy.append(answer_result.accuracy)
        all_completeness.append(answer_result.completeness)
        all_relevance.append(answer_result.relevance)

    # Summary
    print(f"{'=' * 70}")
    print("SUMMARY - averages across all test questions")
    print(f"{'=' * 70}")
    print(f"Average MRR:            {sum(all_mrr) / len(all_mrr):.2f}")
    print(f"Average Keyword Coverage: {sum(all_coverage) / len(all_coverage):.1f}%")
    print(f"Average Accuracy:       {sum(all_accuracy) / len(all_accuracy):.2f}/5")
    print(f"Average Completeness:   {sum(all_completeness) / len(all_completeness):.2f}/5")
    print(f"Average Relevance:      {sum(all_relevance) / len(all_relevance):.2f}/5")


if __name__ == "__main__":
    run_evaluation()