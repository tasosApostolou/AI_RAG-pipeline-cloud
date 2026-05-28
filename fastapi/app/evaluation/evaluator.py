"""
evaluation/evaluator.py
-----------------------
Responsible for evaluating a single RAG API response.

Used by:
    RAGPipeline.answer_with_eval()

It evaluates:
1. Keyword coverage
2. Answer relevance
3. Faithfulness / grounding
"""

from typing import Dict, List


class RAGEvaluator:
    """
    Evaluates a real RAG response.

    It does NOT run retrieval.
    It does NOT generate the answer.
    It only scores the output produced by the RAG pipeline.
    """

    def __init__(self, llm):
        self.llm = llm

    def evaluate_single(
        self,
        question: str,
        answer: str,
        context: str,
        expected_keywords: List[str] | None = None,
    ) -> Dict:
        """
        Evaluate one real API query/response pair.

        Args:
            question: User question from REST API.
            answer: Final generated RAG answer.
            context: Retrieved context used by the RAG answer.
            expected_keywords: Optional keywords expected to appear in retrieved context.

        Returns:
            Dict with evaluation scores.
        """

        expected_keywords = expected_keywords or []

        keyword_coverage = self.evaluate_keyword_coverage(
            expected_keywords=expected_keywords,
            retrieved_context=context,
        )

        relevance_score = self.evaluate_relevance(
            question=question,
            answer=answer,
        )

        faithfulness_score = self.evaluate_faithfulness(
            answer=answer,
            context=context,
        )

        overall = self.calculate_overall(
            keyword_coverage=keyword_coverage,
            relevance_score=relevance_score,
            faithfulness_score=faithfulness_score,
            has_keywords=bool(expected_keywords),
        )

        reasoning = self.generate_reasoning(
            question=question,
            answer=answer,
            context=context,
            keyword_coverage=keyword_coverage,
            relevance_score=relevance_score,
            faithfulness_score=faithfulness_score,
            overall=overall,
        )


        return {
            "keyword_coverage": keyword_coverage,
            "relevance_score": relevance_score,
            "faithfulness_score": faithfulness_score,
            "overall": overall,
            "reasoning": reasoning,
        }

    def evaluate_keyword_coverage(
        self,
        expected_keywords: List[str],
        retrieved_context: str,
    ) -> float:
        """
        Measures how many expected keywords appear in the retrieved context.

        If no expected keywords are provided, returns 0.0.
        """

        if not expected_keywords or not retrieved_context:
            return 0.0

        context_lower = retrieved_context.lower()

        found = sum(
            1
            for keyword in expected_keywords
            if keyword.lower() in context_lower
        )

        return round(found / len(expected_keywords), 2)

    def evaluate_relevance(
        self,
        question: str,
        answer: str,
    ) -> float:
        """
        LLM-as-judge relevance score.

        Checks whether the answer actually addresses the user's question.
        Score: 1-5
        """

        messages = [
            {
                "role": "system",
                "content": (
                    "You are an evaluation judge. "
                    "Score the answer's relevance to the user's question "
                    "from 1 to 5. "
                    "Only output a single number.\n\n"
                    "1 = Completely irrelevant\n"
                    "2 = Tangentially related\n"
                    "3 = Partially relevant\n"
                    "4 = Mostly relevant\n"
                    "5 = Perfectly relevant"
                ),
            },
            {
                "role": "user",
                "content": (
                    f"Question:\n{question}\n\n"
                    f"Answer:\n{answer}\n\n"
                    "Score:"
                ),
            },
        ]

        response = self.llm.invoke(messages)

        return self._safe_float(response.content)

    def evaluate_faithfulness(
        self,
        answer: str,
        context: str,
    ) -> float:
        """
        LLM-as-judge faithfulness score.

        Checks whether the answer is grounded in retrieved context.
        Score: 1-5
        """

        messages = [
            {
                "role": "system",
                "content": (
                    "You are a faithfulness evaluator. "
                    "Score how well the answer is grounded in the provided context "
                    "from 1 to 5. "
                    "Only output a single number.\n\n"
                    "1 = Not grounded at all\n"
                    "2 = Mostly hallucinated\n"
                    "3 = Partially grounded\n"
                    "4 = Mostly grounded\n"
                    "5 = Fully grounded in the context"
                ),
            },
            {
                "role": "user",
                "content": (
                    f"Context:\n{context}\n\n"
                    f"Answer:\n{answer}\n\n"
                    "Score:"
                ),
            },
        ]

        response = self.llm.invoke(messages)

        return self._safe_float(response.content)

    def calculate_overall(
        self,
        keyword_coverage: float,
        relevance_score: float,
        faithfulness_score: float,
        has_keywords: bool,
    ) -> float:
        """
        Calculate weighted overall score.

        If expected keywords exist:
            keyword coverage participates in score.

        If not:
            only relevance + faithfulness are used.
        """

        if has_keywords:
            return round(
                keyword_coverage * 5 * 0.3
                + relevance_score * 0.35
                + faithfulness_score * 0.35,
                2,
            )

        return round(
            relevance_score * 0.5
            + faithfulness_score * 0.5,
            2,
        )
    
    def generate_reasoning(
    self,
    question: str,
    answer: str,
    context: str,
    keyword_coverage: float,
    relevance_score: float,
    faithfulness_score: float,
    overall: float,
) -> str:
        messages = [
            {
                "role": "system",
                "content": (
                    "You are a RAG evaluation explainer. "
                    "Explain briefly why the answer received these evaluation scores. "
                    "Do not re-score. Do not mention hidden reasoning. "
                    "Use 2-4 concise sentences."
                ),
            },
            {
                "role": "user",
                "content": (
                    f"Question:\n{question}\n\n"
                    f"Retrieved context:\n{context}\n\n"
                    f"Generated answer:\n{answer}\n\n"
                    f"Scores:\n"
                    f"- Keyword coverage: {keyword_coverage}\n"
                    f"- Relevance: {relevance_score}/5\n"
                    f"- Faithfulness: {faithfulness_score}/5\n"
                    f"- Overall: {overall}/5\n\n"
                    "Explain why these scores make sense."
                ),
            },
        ]

        response = self.llm.invoke(messages)
        return response.content.strip()

    @staticmethod
    def _safe_float(value: str) -> float:
        """
        Safely parse LLM judge output.
        """

        try:
            return float(value.strip())
        except ValueError:
            return 0.0