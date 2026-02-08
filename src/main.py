from pdf_loader import load_pdf_text
from cleaner import clean_text
from chunking import hybrid_chunking
from embeddings import embed_chunks
from vector_store import build_faiss_index
from rag import rag_answer

from transformers import AutoTokenizer, AutoModelForSeq2SeqLM, pipeline

PDF_PATH = "data/sample_rag_document.pdf"   # change if needed


def load_llm():
    """
    Load FLAN-T5 model in a way that works across
    newer Transformers versions.
    """
    model_name = "google/flan-t5-base"

    tokenizer = AutoTokenizer.from_pretrained(model_name)
    model = AutoModelForSeq2SeqLM.from_pretrained(model_name)

    llm = pipeline(
        task="text-generation",
        model=model,
        tokenizer=tokenizer,
        max_new_tokens=200,
    )

    return llm


def main():
    print(" Loading PDF...")
    raw = load_pdf_text(PDF_PATH)

    if not raw.strip():
        raise ValueError("PDF text is empty. Check the file contents.")

    print(" Cleaning text...")
    clean = clean_text(raw)

    print(" Chunking document...")
    chunks = hybrid_chunking(clean)
    print("Total chunks:", len(chunks))

    print(" Creating embeddings...")
    embeddings = embed_chunks(chunks)

    print(" Building FAISS index...")
    index = build_faiss_index(embeddings)

    print("🤖 Loading LLM (FLAN-T5)... this may take a minute.")
    llm = load_llm()

    print("\n✅ Ready! Ask questions (type 'exit' to quit).")

    while True:
        q = input("\n❓ Question: ")
        if q.lower() == "exit":
            break

        result = rag_answer(q, index, chunks, llm)

        print("\n ANSWER:\n", result["answer"])

        print("\n📚 SOURCES:")
        for s in result["sources"]:
            print(f"\nRank {s['rank']} (distance={s['distance']:.4f})")
            print(s["chunk"][:300])


if __name__ == "__main__":
    main()
