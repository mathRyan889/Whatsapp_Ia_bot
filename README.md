O Stolus WhatsApp AI Bot é um atendente virtual inteligente focado em vendas, qualificação de leads e suporte comercial.

Ele conversa de maneira natural, entende a necessidade do cliente, consulta a base de conhecimento da empresa e possui autonomia para:

✅ apresentar serviços
✅ tirar dúvidas
✅ montar orçamentos
✅ encaminhar fechamento
✅ manter histórico de conversa
✅ responder como um humano em ambiente de WhatsApp

O objetivo é transformar mensagens em oportunidades reais de negócio.

🧠 Como funciona

O bot utiliza:

LLM de alto desempenho para geração de linguagem natural

RAG (Retrieval Augmented Generation) para buscar informações internas

Vetorização de documentos

Integração com WhatsApp via API

Memória contextual por conversa

Fluxo simplificado:

Cliente → WhatsApp → API → IA → Consulta Base → Resposta Natural → Cliente

✨ Principais Recursos
Atendimento Humanizado

Comunicação leve, direta, fluida e adaptada ao formato de chat.

Perfil Comercial

Atua como vendedor ativo, conduz a conversa e incentiva decisões.

Geração de Orçamentos

Pode sugerir valores e propostas conforme regras do negócio.

Consulta Inteligente

Busca respostas dentro dos documentos internos da empresa.

Escalável

Pronto para rodar em containers, servidores cloud ou ambientes locais.

🧩 Stack Tecnológica

Python

FastAPI / Flask

LangChain

ChromaDB

Groq / LLMs compatíveis

WAHA / Webhooks WhatsApp

Docker

Sentence Transformers

PyTorch

📦 Instalação
1) Clonar o projeto
git clone https://github.com/sua-org/stolus-whatsapp-bot.git
cd stolus-whatsapp-bot

2) Criar ambiente virtual
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

3) Instalar dependências
pip install -r requirements.txt

⚙️ Variáveis de Ambiente

Crie um .env:

GROQ_API_KEY=SuaChave
WHATSAPP_TOKEN=SeuToken
CHROMA_DB_DIR=./database
MODEL_NAME=llama-3.3-70b-versatile
TEMPERATURE=0.7

▶️ Executando
uvicorn main:app --host 0.0.0.0 --port 8000


ou

python app.py

🧪 Ambiente com Docker
docker build -t stolus-bot .
docker run -p 8000:8000 stolus-bot

📁 Estrutura do Projeto
📦 stolus-bot
 ┣ 📂 app
 ┣ 📂 rag
 ┣ 📂 services
 ┣ 📂 database
 ┣ 📜 main.py
 ┣ 📜 requirements.txt
 ┗ 📜 README.md

🧠 Treinamento com Documentos (RAG)

Arquivos comerciais, PDFs, contratos, descrições de serviços e scripts de venda podem ser adicionados na pasta de conhecimento.

Depois disso, são vetorizados e passam a compor a inteligência do atendimento.

🎯 Objetivo Comercial

Esse projeto foi criado para:

reduzir tempo de resposta

aumentar taxa de conversão

padronizar abordagem

permitir atendimento 24/7

escalar vendas sem aumentar equipe

🔒 Segurança

Informações sensíveis podem ser controladas por regras de acesso, filtros de contexto e permissões de resposta.

🚀 Futuras Evoluções

envio de propostas automáticas

integração com CRM

funil de vendas inteligente

análise de sentimento

métricas de conversão

multi atendentes IA

🤝 Stolus Tecnologia & Sistemas

Soluções em automação, inteligência artificial e sistemas sob medida para empresas que querem escalar.