from langchain_experimental.text_splitter import SemanticChunker

from langchain_openai.embeddings import OpenAIEmbeddings

text_splitter = SemanticChunker(
     OpenAIEmbeddings(), breakpoint_threshold_type="standard_deviation",
     breakpoint_threshold_amount=1
)

sample = """

# AWS S3 Overview
Amazon S3 is an object storage service that offers scalability, durability, and security.

## Key Features
S3 provides versioning, encryption, and lifecycle management.

## Use Cases
S3 is used for backup, data lakes, and static website hosting.

# AWS EC2 Overview
Amazon EC2 provides scalable virtual servers in the cloud.

## Key Features
EC2 supports multiple instance types and auto scaling.

## Use Cases
EC2 is used for hosting applications and running batch jobs.

"""

docs = text_splitter.create_documents([sample])

print(docs)
