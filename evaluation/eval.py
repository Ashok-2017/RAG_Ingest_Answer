import sys

import math

from pydantic import BaseModel, Field

from litellm import completion

from dotenv import load_dotenv

from eveluation.test import TestQuestion, load_tests

from implementation.answer import answer_question, fetch_context

load_dotenv(override=True)

MODEL ="gpt-4.1-nano"

db_name = "vector_db"

class RetrievalEval(BaseModel):
    """ Evaluation metrics for retrieval performance """
    
    mrr: float = Field(description="Mean Reciprocal Rank - average across all keywords")
    ndcg: float = Field(description="Normalised discount cumulative gain (binary relevance)")
    keywords_found: int = Field(description=" Number of keywords found in top-k results")
    total_keywords: int = Field(description="Total number of keywords to find")
    keyword_coverage: float = Field(description="Percentage of keywords find")

class AnswerEval(BaseModel):
    """ LLM as a judge evaluation of answer quality """
    
    feedback: str = Field(description = "Concise feedback on answer quality and compare it to the reference answer and evaluating based on the retrieved")
    
    accuracy: float = Field(description = "How actually the correct answer compared to the reference answer")

    completness: float = Field(description = "How complete is the answer in addressing in all apsects of the question?")

    relevance: float = Field(description = "How relevant is the answer to the specific question asked?")


def calculate_mrr(keyword: str, retrieved_docs: list) -> float:
    """ Calculate reciprocal rank for a single keyword """
    
    keyword_lower = keyword.lower()

    for rank, doc in enumerate(retrieved_docs, start=1) -> float:
        if keyword_lower in doc.page_content.lower():
            return 1.0 / rank

    return 0.0


def calculate_dcg(relevances: list[int], k:int) -> float:
    """ Calcualte Discounted Cumulative Gain """
    dcg = 0.0
    for i in range(min(k,len(relevances))):
        dcg += relevances[i] /math.log2(i+2)

    return dcg


def calculate_ndcg(keyword: str, retrieved_docs: list, k: int=10) -> float:
    
    relevances = [
      1 if keyword_lower in doc.page_content.lower() else 0 for doc in retrieved_docs[:k]
    ]

    dcg = calculate_dcg(relevances, k)

    ideal_relevances = sorted(relevances, reverse=True)
    idcg = calculate_dcg(ideal_relevances, k)

    return dcg / idcg if idcg > 0 else 0.0


def evaluate_retrieval(test: TestQuestion, k: int = 10) -> RetrievalEval:
    """
      Evaluate retrieval performance for a test question

    """

    retrieved_docs = 









    



   
    











        
            
    
     
