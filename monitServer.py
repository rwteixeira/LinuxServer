# Este programa produzirá informações no formato JSON para acesso autenticado
# via token. Ele coleta dados do sistema operacional Linux, como uso de CPU, memória,
# disco e usuários ativos, e disponibiliza essas informações através de uma API RESTful.
# A API está configurada para rodar em um servidor Flask, acessível na porta 5000
# e pode ser acessada por qualquer IP, mas com autenticação via token para garantir a segurança.
#               Rotas:  /                   - Mensagem de boas-vindas
#                       /status             - Informações de hardware
#                       /usuarios_linux     - Usuários do Linux
#
# Em execução no servidor Linux: monitServer.py
# 20/08/2025 - RWT & Copilot (Codi)

from flask import Flask, jsonify, request
from usuarios_linux import coletar_dados  # importa o módulo

import psutil
import platform
import datetime

app = Flask(__name__)
TOKEN = "221193t"

@app.route('/')
def home():
    return "🚀 API de Monitoramento do Servidor está ativa!"

@app.route('/status')
def status():
    token = request.headers.get('Authorization') or request.args.get('token')
    if token != TOKEN:
        return jsonify({"error": "Token de autenticacao invalida"}), 401
    else:
        boot_time = datetime.datetime.fromtimestamp(psutil.boot_time())
        uptime = datetime.datetime.now() - boot_time

        data = {
            "sistema": platform.system(),
            "versao": platform.version(),
            "arquitetura": platform.machine(),
            "uptime": str(uptime).split('.')[0],
            "cpu_percent": psutil.cpu_percent(interval=1),
            "memoria_total_MB": round(psutil.virtual_memory().total / (1024 ** 2), 2),
            "memoria_usada_MB": round(psutil.virtual_memory().used / (1024 ** 2), 2),
            "disco_total_GB": round(psutil.disk_usage('/').total / (1024 ** 3), 2),
            "disco_usado_GB": round(psutil.disk_usage('/').used / (1024 ** 3), 2),
            "disco_percent": psutil.disk_usage('/').percent
        }
    return jsonify(data)

@app.route('/usuarios_linux', methods=['GET'])
def usuarios_linux():
    token = request.headers.get('Authorization') or request.args.get('token')
    if token != TOKEN:
        return jsonify({"error": "Token de autenticacao invalida"}), 401
    else:
        dados = coletar_dados()
        return jsonify(dados)


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)

    