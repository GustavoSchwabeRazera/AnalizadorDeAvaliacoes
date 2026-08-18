import json
import urllib.request

MODELO = "llama3.2:3b"
URL = "http://localhost:11434/api/chat"

def chamar_IA(mensagem, formato=None):
    corpo = {
        "model": MODELO,
        "messages": mensagem,
        "stream": False,
        "options": {"temperature": 1.5},
    }
    if formato is not None:
        corpo["format"] = formato

    requisicao = urllib.request.Request(
        URL,
        data=json.dumps(corpo).encode("utf-8"),
        headers={"Content-Type": "application/json"}
    )
    with urllib.request.urlopen(requisicao) as conexao: 
        return json.loads(conexao.read())

INSTRUCAO = """
    Voce classifica avaliacoes de produtos em portugues do Brasil.
    Ironia conta como o sentimento real, nao o literal.
"""

ESQUEMA = {
    "type": "object",
    "properties": {
        "sentimento": {
            "type": "string",
            "enum": ["positivo", "neutro", "negativo"]
        },
        "motivo": {
            "type": "string"
        }
    },
    "required": ["sentimento", "motivo"]
}

def classificar(texto):
    mensagem = [
        {"role": "system", "content": INSTRUCAO},
        {"role": "user", "content": texto}
    ]
    formato = ESQUEMA
    saida = chamar_IA(mensagem, formato)
    
    conteudo_str = saida["message"]["content"]
    return json.loads(conteudo_str)

VALOR = {"positivo": 1, "neutro": 0, "negativo": -1}

with open("avaliacoes.json", encoding="utf-8") as arquivo:
    dados = json.load(arquivo)

resultados = []

for avaliacao in dados["avaliacoes"]:
    analise = classificar(avaliacao["texto"])
    
   
    resultado_item = {
        "id": avaliacao["id"],
        "nota": avaliacao["nota"],
        "texto": avaliacao["texto"],
        "sentimento": analise["sentimento"],
        "motivo": analise["motivo"]
    }

    resultados.append(resultado_item)
    print(f"Id {resultado_item['id']} - Nota: {resultado_item['nota']} - Sentimento: {resultado_item['sentimento']}")


notas = [VALOR[r["sentimento"]] for r in resultados]

media = sum(notas) / len(notas)

positivas = notas.count(1)
negativas = notas.count(-1)
neutros = notas.count(0)

print()
print("Produto: ", dados["produto"])
print(len(notas), "Avaliacoes")
print("Media de sentimento: %+.2f (escala -1 a + 1)" % media)
print("Positivas: %d | Negativas: %d | Neutras: %d" % (positivas, negativas, neutros))
print("Qualidade percebida: %.1f / 10 ✨" % ((media + 1) * 5))


