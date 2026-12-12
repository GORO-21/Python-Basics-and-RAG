from rag_crash_course_kn.data_loader import load_all_documents
from rag_crash_course_kn.embedding import EmbeddingPipeline
from rag_crash_course_kn.vectorstore import FaissVectorStore



# Example usage 

if __name__ == "__main__":
    docs = load_all_documents("data/pdf")
    store = FaissVectorStore("faiss_store")
    store.build_from_documents(docs)

    store.load()
    print(store.query("What is chunking? ", top_k = 3 ))
    




    
