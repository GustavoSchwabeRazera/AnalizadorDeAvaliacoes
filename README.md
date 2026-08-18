# Classificador de Sentimento de Avaliações com IA Local (Ollama)

Este projeto é um script em Python que utiliza inteligência artificial local (via [Ollama](https://ollama.com/)) para ler um arquivo de avaliações de produtos e classificar automaticamente o sentimento de cada comentário em **positivo**, **neutro** ou **negativo**, justificando o motivo.

O projeto utiliza o modelo **Llama 3.2 (3B)** e faz uso da funcionalidade de saída estruturada (JSON Schema) para garantir que a IA responda exatamente no formato necessário para o processamento dos dados.

## Funcionalidades

- Lê um arquivo `avaliacoes.json` contendo reviews de um produto.
- Envia os textos para uma API local do Ollama.
- Classifica o sentimento de cada avaliação lidando com nuances, como ironia.
- Calcula a média de sentimento do produto (escala de -1 a +1).
- Gera uma nota de "Qualidade Percebida" de 0 a 10 baseada na análise textual.

## Pré-requisitos

Antes de executar o projeto, você precisará ter o seguinte instalado em sua máquina:

1. **Python 3.8+** (Apenas bibliotecas nativas são usadas: `json` e `urllib.request`).
2. **Ollama**: Ferramenta para rodar LLMs localmente. [Baixe aqui](https://ollama.com/download).

Após instalar o Ollama, baixe o modelo utilizado no projeto rodando o seguinte comando no seu terminal:

```bash
ollama run llama3.2:3b
