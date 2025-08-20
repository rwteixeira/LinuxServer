import subprocess
import json

def listar_usuarios():
    # Lista todos os usuários do sistema
    resultado = subprocess.run(['cut', '-d:', '-f1', '/etc/passwd'], capture_output=True, text=True)
    usuarios = resultado.stdout.strip().split('\n')
    return usuarios

def info_usuario(usuario):
    # Verifica grupos e processos ativos
    grupos = subprocess.run(['groups', usuario], capture_output=True, text=True).stdout.strip()
    processos = subprocess.run(['pgrep', '-u', usuario], capture_output=True, text=True).stdout.strip().split('\n')
    return {
        "usuario": usuario,
        "grupos": grupos,
        "processos_ativos": [p for p in processos if p]
    }

def coletar_dados():
    usuarios = listar_usuarios()
    dados = []
    for u in usuarios:
        try:
            dados.append(info_usuario(u))
        except Exception:
            continue
    return dados

if __name__ == "__main__":
    dados = coletar_dados()
    print(json.dumps(dados, indent=4))