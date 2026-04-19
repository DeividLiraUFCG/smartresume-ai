# SmartResume AI

## 👨‍💻 Integrantes
- Deivid Lira - 2415050002
- Luiz Matias da Silva Neto - 2415050003
- Wesley Raiff Araujo Silva - 2415050053

---

## 📌 Descrição do Projeto
O SmartResume AI é uma aplicação que utiliza um modelo de linguagem (LLM) executado localmente via Ollama para realizar análise inteligente de textos.

O sistema permite que o usuário insira um texto e receba automaticamente uma resposta estruturada contendo:

- Resumo do conteúdo
- Classificação por categoria
- Pontos-chave
- Recomendações

A proposta demonstra o uso prático de Inteligência Artificial em tarefas de análise textual e apoio à decisão.

---

## 🧠 Uso de LLM
O projeto utiliza o modelo **Mistral**, executado localmente através do **Ollama**.

O backend envia um prompt estruturado para o modelo e recebe como resposta um JSON com as informações analisadas.

---

## ⚙️ Tecnologias Utilizadas

### Backend
- Python
- FastAPI
- Uvicorn
- Requests

### Frontend
- Angular
- TypeScript
- HTML e CSS

### Inteligência Artificial
- Ollama
- Modelo Mistral (LLM)

---

## 🔗 Arquitetura do Sistema

Frontend (Angular)  
⬇  
Backend (FastAPI)  
⬇  
Ollama (LLM local)

---

## 🚀 Funcionalidades

- Entrada de texto pelo usuário
- Processamento via LLM
- Geração automática de análise
- Retorno estruturado em JSON
- Exibição dos resultados na interface

---

## ▶️ Como Executar o Projeto

### 🔹 Backend
```bash
cd backend
venv\Scripts\activate
python -m uvicorn main:app --reload