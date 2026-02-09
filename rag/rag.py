import os
from decouple import config
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma
from langchain_community.document_loaders import PyPDFLoader
from langchain_huggingface import HuggingFaceEmbeddings

# Carrega variáveis
os.environ['GROQ_API_KEY'] = config('GROQ_API_KEY')

def ingest_data():
    file_path = '/app/rag/data/Stolus_atendimento.pdf'
    persist_directory = '/app/chroma_data'
    
    if not os.path.exists(file_path):
        print(f"❌ ERRO: Arquivo não encontrado em {file_path}")
        return

    print("📄 Carregando PDF...")
    loader = PyPDFLoader(file_path)
    docs = loader.load()

    print("✂️  Dividindo texto...")
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
    )
    chunks = splitter.split_documents(docs)

    print("🧠 Gerando Embeddings (Modelo: all-MiniLM-L6-v2)...")
    # CORREÇÃO AQUI: Especificando o modelo de 384 dimensões
    embedding = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

    # Verifica se já existe banco para evitar duplicidade ou erros
    if os.path.exists(persist_directory):
        print("⚠️  Nota: Sobrescrevendo/Adicionando ao banco existente.")

    vector_store = Chroma(
        embedding_function=embedding,
        persist_directory=persist_directory,
    )

    print(f"💾 Salvando {len(chunks)} fragmentos no ChromaDB...")
    vector_store.add_documents(chunks)
    
    print("✅ Concluído! Banco vetorial recriado com sucesso.")

if __name__ == '__main__':
    ingest_data()