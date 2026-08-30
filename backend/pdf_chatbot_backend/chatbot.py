import os
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough


def get_llm(api_key: str):
    return ChatGroq(
        groq_api_key=api_key,
        model_name="openai/gpt-oss-20b",
        temperature=0.2
    )


def format_docs(docs):
    return "\n\n".join(doc.page_content for doc in docs)


def build_qa_chain(vectorstore, retriever, api_key: str = None):
    if api_key is None:
        api_key = os.getenv("GROQ_API_KEY")

    llm = get_llm(api_key)

    system_prompt = (
        "You are a helpful assistant answering questions about a PDF document. "
        "Use the following retrieved context to answer the question. "
        "If you don't know the answer based on the context, say you don't know. "
        "Keep answers concise and clear.\n\nContext:\n{context}"
    )

    prompt = ChatPromptTemplate.from_messages([
        ("system", system_prompt),
        ("human", "{input}"),
    ])

    chain = (
        {"context": retriever | format_docs, "input": RunnablePassthrough()}
        | prompt
        | llm
        | StrOutputParser()
    )

    return {"chain": chain, "retriever": retriever}


def ask_question(qa_chain, query: str):
    chain = qa_chain["chain"]
    retriever = qa_chain["retriever"]
    sources = retriever.invoke(query)
    answer = chain.invoke(query)
    return answer, sources
