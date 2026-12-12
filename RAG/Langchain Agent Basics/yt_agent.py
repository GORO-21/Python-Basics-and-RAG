# # ## Agent that summarizes or ask question from yt video 



import os
from pathlib import Path

from dotenv import load_dotenv
from langchain_chroma import Chroma
from langchain_community.document_loaders import YoutubeLoader
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_groq import ChatGroq
from sentence_transformers import SentenceTransformer

# BASE_DIR = Path(__file__).resolve().parent
# load_dotenv(BASE_DIR / ".env", override=True, encoding="utf-8-sig")
# print("Groq key loaded:", bool(os.getenv("GROQ_API_KEY")))






# # embeddings = HuggingFaceEmbeddings(
# #     model_name="sentence-transformers/all-MiniLM-L6-v2",
# #     encode_kwargs={"normalize_embeddings": True},
# # )



# # One persistent database for all videos



# def add_video(video_url: str) -> str:

#     """Index a video if it isn't already stored. Returns its video_id."""
#     embeddings = HuggingFaceEmbeddings(model_name="Qwen/Qwen3-VL-Embedding-2B")
#     splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=100)
#     video_id = YoutubeLoader.extract_video_id(video_url) # Extract unique video id 
#     embeddings = model.encode_docmuent()

#     vectorstore = Chroma(
#     collection_name="youtube_videos",
#     embedding_function=embeddings,
#     persist_directory=str(BASE_DIR / "chroma_db"),
#     )

#     # Skip work if this video is already in the database
#     if vectorstore.get(where={"video_id": video_id}, limit=1)["ids"]:
#         return video_id # This code is to check whether video_id is present in database

#     transcript = YoutubeLoader.from_youtube_url(
#         video_url, language=["en", "hi"]
#     ).load()    # To load youtube videos

#     if not transcript:
#         raise ValueError("No transcript found for this video.")

#     docs = splitter.split_documents(transcript) 
#     # Step that create chunks, this creates chunks and overlap
#     # we split document into chunks and then model in preprocessing layer makes tokens out of it  

#     for d in docs:
#         d.metadata["video_id"] = video_id 
#         print(d.metadata)
#         # creates a dict with key (str)  and value (video id)
#         # tag chunks so we can filter later
#         # Once there are many videos in database a similarity search will return most relevant chunks regardless of which videos they belong to 
#     vectorstore.add_documents(docs)
#     print(video_id)
#     return video_id

# url = "https://youtu.be/DwluoN67e84?si=8yJK3Gki94tUdg_b"
# vid = add_video(url)



# # def get_response_from_query(query: str, video_id: str, k: int = 4):
# #     docs_simi = vectorstore.similarity_search( query, k=k, filter={"video_id": video_id})
# #     docs_page_content = " ".join([d.page_content for d in docs_simi])  # Join 3 docs which is sent
    
# #     # docs_simi store similarity search output 
# #     # docs_page_content stores joined similar values and store it in docs_page_content to pass to LLM as information  
    
# #     chat_model = ChatGroq(
# #     model="openai/gpt-oss-120b",
# #     temperature=0.5,
# # )
# #     prompt_template_name = PromptTemplate(
# #         input_variable = ["docs_simi", ]
# #         template = ""

# #     )
# # if __name__ == "__main__":
# #     url = "https://youtu.be/DwluoN67e84?si=8yJK3Gki94tUdg_b"
# #     vid = add_video(url)
# #     for doc in get_response_from_query("What is this video about?", vid):
# #         print(doc.page_content[:200], "\n---")

"""Index YouTube transcripts into Chroma and search them.

Install:
    pip install langchain-community langchain-chroma langchain-huggingface \
        langchain-text-splitters sentence-transformers youtube-transcript-api
"""

from pathlib import Path

from langchain_chroma import Chroma
from langchain_community.document_loaders import YoutubeLoader
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.prompts import PromptTemplate
from langchain_classic.chains import LLMChain

BASE_DIR = Path(__file__).resolve().parent

# Created once and reused by every call
MODEL_NAME = "Qwen/Qwen3-VL-Embedding-2B"

embeddings = HuggingFaceEmbeddings(model_name=MODEL_NAME)
splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=100)
vectorstore = Chroma(
    collection_name="youtube_" + MODEL_NAME.split("/")[-1],
    embedding_function=embeddings,
    persist_directory=str(BASE_DIR / "chroma_db"),
)


def add_video(video_url: str) -> str:
    """Index a video if it isn't already stored. Returns its video_id."""
    video_id = YoutubeLoader.extract_video_id(video_url)

    # Skip work if this video is already in the database
    if vectorstore.get(where={"video_id": video_id}, limit=1)["ids"]:
        return video_id

    transcript = YoutubeLoader.from_youtube_url(
        video_url, language=["en", "hi"]
    ).load()

    if not transcript:
        raise ValueError("No transcript found for this video.")

    docs = splitter.split_documents(transcript)

    # Tag chunks so searches can be filtered by video
    for doc in docs:
        doc.metadata["video_id"] = video_id

    ids = [f"{video_id}_{i}" for i in range(len(docs))]
    vectorstore.add_documents(docs, ids=ids)  # embedding happens here
    return video_id


# def search_video(video_id: str, query: str, k: int = 4):
#     """Return the k chunks of one video that best match the query."""
#     return vectorstore.similarity_search(query, k=k, filter={"video_id": video_id})

def get_response_from_query(query: str, video_id: str, k: int = 4):
    docs_simi = vectorstore.similarity_search( query, k=k, filter={"video_id": video_id})
    docs_page_content = " ".join([d.page_content for d in docs_simi])  # Join 3 docs which is sent

    
    # docs_simi store similarity search output 
    # docs_page_content stores joined similar values and store it in docs_page_content to pass to LLM as information  
    


    chat_model = ChatGroq(
        model="openai/gpt-oss-120b",
        temperature=0.5,
)
    prompt_template_name = PromptTemplate(
        input_variable = ["question", "docs_simi" ],
                template = """You are a helpful YouTube assistant that can answer questions about videos
                            based on the video's transcript.

                            Answer the following question: {question}
                            By searching the following video transcript: {docs}

                            Only use the factual information from the transcript to answer the question.

                            If you feel like you don't have enough information to answer the question,
                            say "I don't know".

                            Your answers should be detailed.""")

    chain = LLMChain(llm=chat_model,prompt = prompt_template_name)

    response = chain.run(question= query, docs = docs_page_content)
    return response





# if __name__ == "__main__":
#     url = input("YouTube URL: ").strip()
#     vid = add_video(url)
#     print(f"Indexed video: {vid}")

#     question = input("Question: ").strip()
#     for n, doc in enumerate(search_video(vid, question), start=1):
#         print(f"\n--- Result {n} ---\n{doc.page_content}")
