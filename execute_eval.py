from eval import evaluate_retrieval, evaluate_answer

from evaluation.test import TestQuestion, load_tests


evaluate_retrieval(example)

eval, answer, chunks = evaluate_answer(example) 


print(eval.feedback)

print(eval.accuracy)

print(eval.completeness)

print(eval.relevance)
