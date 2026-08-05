
# from langchain.document_loaders import YoutubeLoader
# from langchain.text_splitter import RecursiveCharacterTextSplitter
# from langchain.embeddings import OpenAIEmbeddings
# from dotenv import load_dotenv

# from langchain.llms import OpenAI
# from langchain.chains import LLMChain
# from langchain import PromptTemplate
# from langchain.vectorstores import FAISS

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_ollama import OllamaEmbeddings
from langchain_community.document_loaders import YoutubeLoader
from langchain_community.vectorstores import FAISS
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.prompts import PromptTemplate

load_dotenv()

llm=ChatOpenAI(
    api_key="sk-ba77e3958fb72909-609bdb-6a49e8eb",
    base_url="http://localhost:20128/v1",
    model="oc/deepseek-v4-flash-free",
    temperature=0.7,
)


embeddings = OllamaEmbeddings(
    model="nomic-embed-text"
)

def create_vector_db(video_url)->FAISS:
    loader= YoutubeLoader.from_youtube_url(video_url, add_video_info=False)
    transcript=loader.load()

    text_splitter= RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=100)
    docs=text_splitter.split_documents(transcript)

    db=FAISS.from_documents(docs,embeddings)
    return db


def get_response_from_query(db,query,k=2):
    docs=db.similarity_search(query,k=k)
    docs_page_content= " ".join([d.page_content for d in docs])

    prompt=PromptTemplate( input_variables=["question","docs"],
    template="""
    You are a helpful AI assistant.

    Answer the user's question ONLY using the information provided in the context below.

    If the answer is not present in the context, say:
    "I couldn't find the answer in the provided context."

    Context:
    {docs}

    Question:
    {question}

    Answer:"""
    )

    chain=prompt|llm
    response=chain.invoke({"question":query,
                           "docs":docs_page_content})
    return response.content.replace("\n",""),docs

