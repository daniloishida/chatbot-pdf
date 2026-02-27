# 🚀 QUICKSTART - Chatbot PDF em 5 Minutos

## Step 1: Instalar

```bash
pip install -r requirements.txt
```

Tempo estimado: 2-3 minutos

## Step 2: Adicionar Documentos

Coloque seus PDFs em `inputs/`:

```bash
# Já existe:
inputs/
  ├── 01_machine_learning_intro.txt
  ├── 02_python_data_science.txt
  ├── 03_deep_learning.txt
  └── 04_nlp.txt
```

## Step 3: Executar

### Opção A: Web Interface ⭐ Recomendado

```bash
streamlit run app_chatbot.py
```

Acessa automaticamente em: http://localhost:8501

### Opção B: Terminal

```bash
python chatbot_pdf.py
```

Tipo:
```
Você: O que é Machine Learning?
🤖 Assistente: [resposta baseada nos documentos]
Você: sair
```

### Opção C: Python Code

```python
from chatbot_pdf import ChatbotPDF

chat = ChatbotPDF("inputs")
chat.carregar_pdfs()
chat.criar_indice()
resposta = chat.responder("Sua pergunta?")
print(resposta)
```

## 4️⃣ Fazer Perguntas

Exemplos que funcionam:

```
❓ O que é Deep Learning?
❓ Como Python ajuda em Data Science?
❓ Qual é a diferença entre RNN e CNN?
❓ Como funciona NLP?
```

## 🔑 Usar OpenAI (Opcional)

Para respostas inteligentes com IA:

1. Criar `.env`:
```env
OPENAI_API_KEY=sk-sua-chave
```

2. Obter chave em: https://platform.openai.com/api-keys

Sem isso, funciona com busca simples (grátis)!

## ✅ Pronto!

Você tem um chatbot funcionando! 🎉

---

## 📚 Próximos Passos

- Ver exemplos avançados: `python exemplo_uso_chatbot.py`
- Documentação completa: `README.md`
- Detalhes técnicos: `TECHNICAL.md`

---

**⏱️  Total: ~5 minutos**
