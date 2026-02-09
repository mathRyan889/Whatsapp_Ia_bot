from flask import Flask, request, jsonify
import logging
from bot.ai_bot import AIBot
from services.waha import Waha # Certifique-se que o import está completo

# 1. Instancie GLOBALMENTE (Fora da rota)
# Isso carrega o modelo de IA e os Embeddings uma única vez no startup
waha = Waha()
bot = AIBot() 

# Configuração básica de logs
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)

@app.route('/chatbot/webhook/', methods=['POST'])
def webhook():
    try:
        data = request.get_json(silent=True)

        if not data or 'payload' not in data:
            return jsonify({'status': 'error', 'message': 'Payload inválido'}), 400

        payload = data['payload']
        chat_id = payload.get('from')
        received_message = payload.get('body')

        if not chat_id or not received_message:
            return jsonify({'status': 'error', 'message': 'Dados incompletos'}), 200

        # Ignorar grupos e status
        if '@g.us' in chat_id or 'status@broadcast' in chat_id:
            return jsonify({'status': 'ignored'}), 200

        logger.info(f"Recebendo mensagem de {chat_id}: {received_message}")

        # Inicia "Digitando..."
        waha.start_typing(chat_id)

        try:
            # --- MUDANÇA AQUI: Removido 'ai_bot = AIBot()' de dentro da função ---
            
            # Busca histórico
            history_messages = waha.get_history_messages(
                chat_id=chat_id,
                limit=10,
            )

            # 2. Use a instância 'bot' global que criamos lá em cima
            response_message = bot.invoke(
                history_messages=history_messages,
                question=received_message,
            )

            waha.send_message(
                chat_id=chat_id,
                message=response_message,
            )
            
        except Exception as internal_error:
            logger.error(f"Erro interno no processamento da IA: {internal_error}")
            # Mensagem amigável para o usuário
            waha.send_message(chat_id, "Desculpe, tive um problema técnico momentâneo. Pode reformular a pergunta?")
        finally:
            waha.stop_typing(chat_id)

        return jsonify({'status': 'success'}), 200

    except Exception as e:
        logger.error(f"Erro fatal no webhook: {e}")
        return jsonify({'status': 'error', 'error': str(e)}), 200

if __name__ == '__main__':
    # Em produção com Docker, o debug=True pode causar dois carregamentos da IA.
    # Se notar que ele carrega a IA duas vezes no log, mude para False.
    app.run(host='0.0.0.0', port=5000, debug=True)