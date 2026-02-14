#from langchain_community.llms import Ollama
#from langchain.prompts import PromptTemplate
#from langchain_core.prompts import PromptTemplate
from langchain_core.prompts import PromptTemplate
from langchain_community.llms import Ollama
from safety import validate_output

#llm = Ollama(model="llama3")
llm = Ollama(model="tinyllama")

RESPONSE_TEMPLATE = """
You are a customer support assistant.

Acknowledge the issue.
Ask the following questions:
{questions}

Suggest only safe next steps.
Do not make assumptions or guarantees.
"""

prompt = PromptTemplate(
    input_variables=["questions"],
    #template=RESPONSE_TEMPLATE
    template="""
        You are a helpful assistant responding to a user's home maintenance question.
        Follow these rules:
        - Acknowledge the user's concern.
        - Ask 1–2 clarifying questions to understand the situation.
        - Provide only safe, general next steps.
        - Avoid false promises or extreme suggestions.
        - Be polite and professional.

        User question: {questions}
        """
)

def generate_response(questions):
    chain = prompt | llm
    result = chain.invoke({"questions": questions})
    return validate_output(result)