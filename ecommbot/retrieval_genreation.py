import os
from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
# Replaced OpenAI with Google GenAI
from langchain_google_genai import ChatGoogleGenerativeAI
from ecommbot.ingest import ingestdata

load_dotenv()

def generation(vstore):
    # Configure retriever to fetch the top 3 most relevant product snippets
    retriever = vstore.as_retriever(search_kwargs={"k": 3})

    PRODUCT_BOT_TEMPLATE = """
    Your ecommercebot bot is an expert in product recommendations and customer queries.
    It analyzes product titles and reviews to provide accurate and helpful responses.
    Ensure your answers are relevant to the product context and refrain from straying off-topic.
    Your responses should be concise and informative.

    CONTEXT:
    {context}

    QUESTION: {question}

    YOUR ANSWER:
    """

    prompt = ChatPromptTemplate.from_template(PRODUCT_BOT_TEMPLATE)

    # Initialize Gemini 2.5 Flash
    # temperature=0.3 keeps the bot factual and consistent for e-commerce
    llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.3)

    # Building the LCEL (LangChain Expression Language) Chain
    chain = (
        {"context": retriever, "question": RunnablePassthrough()}
        | prompt
        | llm
        | StrOutputParser()
    )

    return chain

if __name__ == '__main__':
    # Load the existing Astra DB vector store
    vstore = ingestdata("done")
    
    # Initialize the generation chain
    chain = generation(vstore)
    
    # Test query
    print(chain.invoke("can you tell me the best bluetooth buds?"))