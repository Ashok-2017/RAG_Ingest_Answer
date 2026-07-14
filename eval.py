import sys

import math

from pydantic import BaseModel, Field

from litellm import completion

from dotenv import load_dotenv

from evaluation.test import TestQuestion, load_tests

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

    for rank, doc in enumerate(retrieved_docs, start=1):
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
      
      Args:
          test: TestQuestion object containing question and keywords
          k: Number of top documents to retrieve (default 10)

      Returns:
        RetrievalEval object with MRR, nDCG and keyword coverage metrics
    """

    retrieved_docs = fetch_context(test.question)

    # Calculate MRR (Average using all key words)

    mrr_scores = [calculate_mrr(keyword, retrieved_docs) for keyword in test.keywords]
    
    avg_mrr = sum(mrr_scores) / len(mrr_scores) if mrr_scores else 0.0


    # Calculate nDCG (average across all keywords)

    ndcg_scores = [calculate_ndcg(keyword, retrieved_docs, k) for keyword in test.keywords]
    avg_ndcg = sum(ndcg_scores) / len(ndcg_scores) if ndcg_scores else 0.0

   # Calculate keyword coverage 
     
    keywords_found = sum(1 for score in mrr_scores if score > 0)
    total_keywords = len(test.keywords)
    keyword_coverage = (keywords_found / total_keywords * 100) if total_keywords > 0 else 0.0
    

    return RetrievalEval(
      mrr=avg_mrr,
      ndcg=avg_ndcg,
      keywords_found = keywords_found,
      total_keywords = total_keywords,
      keyword_coverage = keyword_coverage
      )


def evaluate_answer(test: TestQuestion) -> tuple[AnswerEval, str, list]:
    """
    Evaluate answer quality using LLM as a judge

    Args:
      test: Test question object containing question and reference answer

    """

    generated_answer, retrieved_docs = answer_question(test.question)


    #LLM judge prompt

    judge_messages = [
       {
        "role": "system",
        "content": "You are an expert evaluator"
       },

       {
        "role": "user",
        "content": f""" Question:
 {test.question}

Generated Answer:
{generated_answer}

Reference Answer:
{test.reference_answer}

"""
}
]
   # Call LLM judge with structured outputs

    judge_response = completion(mode=MODEL, messages=judge_messages, response_format=AnswerEval)

    answer_eval = AnswerEval.model_validate_json(judge_response.choices[0].message.content)

    return answer_eval, genrated_answer, retrieved_docs
  

 
       





      


















 

   
 

    


 
           









    



   
    











        
            
    
     
