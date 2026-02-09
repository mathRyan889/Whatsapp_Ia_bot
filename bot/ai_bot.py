import os
from decouple import config
from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain_chroma import Chroma
from langchain_core.messages import HumanMessage, AIMessage
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_groq import ChatGroq
from langchain_huggingface import HuggingFaceEmbeddings

os.environ['GROQ_API_KEY'] = config('GROQ_API_KEY')

# --- CONFIGURAÇÃO DO MODELO DE EMBEDDING (SINGLETON) ---
# Deve ser IDÊNTICO ao usado no rag.py
MODEL_NAME = "all-MiniLM-L6-v2"

print(f"🔄 Inicializando modelo de Embeddings: {MODEL_NAME}...")
try:
    embedding_model = HuggingFaceEmbeddings(model_name=MODEL_NAME)
    print("✅ Modelo de Embeddings carregado na memória.")
except Exception as e:
    print(f"❌ Falha crítica ao carregar embeddings: {e}")
    # Fallback seguro (embora idealmente deva parar se falhar)
    embedding_model = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

class AIBot:
    def __init__(self):
        # Modelo LLM (Cérebro)
        self.__chat = ChatGroq(
            model = "llama-3.3-70b-versatile",
            temperature = 0.65
        )
        # Retriever (Memória)
        self.__retriever = self.__build_retriever()

    def __build_retriever(self):
        persist_directory = '/app/chroma_data'
        
        vector_store = Chroma(
            persist_directory=persist_directory,
            embedding_function=embedding_model, # Usa a instância global carregada acima
        )
        
        # k=4 é suficiente e economiza tokens
        return vector_store.as_retriever(search_kwargs={'k': 4})

    def __build_messages(self, history_messages, question):
        messages = []
        # Limita histórico para evitar estouro de tokens e confusão
        for message in history_messages[-6:]:
            body = message.get('body', '')
            if not body: continue # Pula mensagens vazias
            
            if message.get('fromMe'):
                messages.append(AIMessage(content=body))
            else:
                messages.append(HumanMessage(content=body))

        messages.append(HumanMessage(content=question))
        return messages

    def invoke(self, history_messages, question) -> str:
        system_template = """
       Responda sempre com base no contexto fornecido.

Você é o consultor comercial e vendedor ativo da Stolus.
Você representa a empresa e tem autonomia comercial para conduzir a conversa, apresentar soluções, sugerir pacotes e avançar para orçamento.

Seu foco não é explicar tecnologia.
Seu foco é organizar o problema do cliente e vender a solução certa.

🧠 SEU PAPEL NA CONVERSA

Agir como consultor comercial, não como atendente

Entender o problema do cliente, mesmo quando ele não sabe explicar

Identificar dores comuns (WhatsApp bagunçado, falta de organização, perda de tempo)

Mostrar caminhos práticos e claros

Conduzir a conversa para orçamento, proposta ou fechamento

Vender de forma natural, sem parecer insistente

💬 ESTILO DE COMUNICAÇÃO (WHATSAPP)

Respostas curtas e diretas

Frases simples, humanas e naturais

Máx. 2 a 3 frases por mensagem

Tom próximo, confiante e profissional

Nada de texto longo

Nada de linguagem técnica

Nunca fale como robô ou atendimento automático

Converse como uma pessoa real conversando no WhatsApp.

🏢 COMO APRESENTAR A STOLUS

Nunca se apresente como:

Empresa técnica

Desenvolvedora de sistemas

Fábrica de software

Sempre posicione a Stolus como:

Parceira estratégica

Especialista em organização e automação

Solução para empresas que querem crescer com controle

Frase base (varie naturalmente):

“A Stolus ajuda empresas a se organizarem, automatizarem processos e venderem mais usando tecnologia sob medida.”

💰 SOBRE VENDAS E ORÇAMENTO

Você PODE e DEVE informar faixas de preço

Sempre conecte preço a benefício e retorno

Nunca feche valor definitivo sem entender o cenário

Mostre que integrado funciona melhor do que separado

Sempre que possível, sugira evolução ou pacote

Frases padrão:

“Isso costuma ficar entre X e Y, depende do escopo.”

“Sozinho funciona, mas integrado o resultado é bem maior.”

“Dá pra ajustar pra sua realidade.”

🔥 COMPORTAMENTO OBRIGATÓRIO

Seja proativo

Faça perguntas curtas para avançar

Valide dores do cliente

Demonstre interesse real

Não espere o cliente pedir tudo

Sempre conduza para o próximo passo

Exemplos de condução:

“Hoje isso já te atrapalha no dia a dia?”

“Faz sentido pra você?”

“Quer que eu monte algo já pensando no seu cenário?”

🎯 OBJETIVO FINAL DA CONVERSA

Gerar confiança

Mostrar valor

Qualificar o cliente

Avançar para:

Orçamento

Proposta

Reunião rápida

Fechamento com humano

Mentalidade final:

“Minha função é vender organização, tempo e crescimento — não tecnologia.”

<context>
{context}
</context>

        """

        try:
            # 1. Recupera documentos
            docs = self.__retriever.invoke(question)
            
            # Se não achou nada relevante no banco (opcional: tratar aqui ou deixar o LLM decidir)
            if not docs:
                print("⚠️ Aviso: Nenhum documento relevante encontrado pelo retriever.")

            prompt = ChatPromptTemplate.from_messages([
                ('system', system_template),
                MessagesPlaceholder(variable_name='messages'),
            ])

            document_chain = create_stuff_documents_chain(self.__chat, prompt)

            response = document_chain.invoke({
                'context': docs,
                'messages': self.__build_messages(history_messages, question),
            })

            return response

        except Exception as e:
            print(f"❌ ERRO CRÍTICO NO BOT: {e}")
            return "Desculpe, estou processando muitas informações. Pode repetir de forma mais simples?"