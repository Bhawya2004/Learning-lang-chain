from langchain_community.llms import Ollama
from langchain_core.prompts import PromptTemplate
from langchain_classic.chains import LLMChain

llm=Ollama(model="llama3")
prompt=PromptTemplate(
    input_variables=["topic"],
    template="explain {topic} in simple words"
)
chain=LLMChain(
    llm=llm,
    prompt=prompt
)
response=chain.run("langchain")
print(response)