import json

from pathlib import Path

from pydantic import BaseModel, Field

TEST_FILE = str(Path(__file__).parent / "test.jsonl")

class TestQuestion(BaseModel):
    """ A Test question with extended keyword. """

    question: str = Field(description="The question to ask the RAG system")
    category: str = Field(description="Question category (e.g. direct_fact, spanning)")


def load_tests() -> list[TestQuestion]:
    """ Load test question from JSON file """
    
    tests = []

    with open(TEST_FILE, "r", encoding="utf-8") as f:
        for line in f:
            data = json.loads(line.strip())
            tests.append(TestQuestion(**data))
    
    return tests

test = load_tests()

if __name__ == "__main__":
    example = test[0]
    print(example.question)
    print(example.category)
    
 
