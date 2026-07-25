from langchain_openai import ChatOpenAI

from langchain_core.prompts import PromptTemplate

from langchain_core.output_parsers import StrOutputParser

from langchain_core.runnables import RunnableSequence, RunnableParallel, RunnablePassthrough

passthrough = RunnablePassthrough()

model = ChatOpenAI()

parser = StrOutputParser()

prompt1 = PromptTemplate(
          template = 'Geneate a LinkedIn post about {topic}',
          input_variables = ['topic']
  )

prompt2 = PromptTemplate(
    template = 'Generate a tweet about {topic}',
    input_variables = ['topic']
)


topic_gen_chain = RunnableSequence(prompt1, model, parser)

parallel_chain = RunnableParallel({
       'tweet': passthrough,
       'explanation': RunnableSequence(prompt2, model, parser)
})

final_chain = RunnableSequence(topic_gen_chain, parallel_chain)

print(final_chain) 
