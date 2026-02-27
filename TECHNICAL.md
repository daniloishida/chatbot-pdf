# 📁 Estrutura do Projeto

```
chatbot-pdf/
├── README.md                      # 📖 Documentação principal
├── QUICKSTART.md                  # 🚀 Início rápido
├── requirements.txt               # 📦 Dependências
├── .gitignore                     # 🚫 Git ignore
├── .env.example                   # 🔑 Template env
│
├── chatbot_pdf.py                 # 🤖 Classe principal do chatbot
├── app_chatbot.py                 # 🌐 Interface Streamlit
├── criar_pdfs.py                  # 📄 Converter TXTs em PDFs
├── exemplo_uso_chatbot.py         # 💡 Exemplos de código
│
├── inputs/                        # 📚 Documentos (PDFs/TXTs)
│   ├── 01_machine_learning_intro.txt
│   ├── 02_python_data_science.txt
│   ├── 03_deep_learning.txt
│   ├── 04_nlp.txt
│   └── ... seus PDFs aqui
│
└── data/                          # 💾 Cache de índices
    └── chatbot_index.pkl
```

## Arquivos Principais

### `chatbot_pdf.py`
Classe `ChatbotPDF` - Core do sistema
- Extrair texto de PDFs
- Criar embeddings
- Busca vetorial FAISS
- Geração de respostas

### `app_chatbot.py`
Interface web com Streamlit
- Chat interativo bonito
- Painel de controle
- Estatísticas de índice

### `criar_pdfs.py`
Utilitário para converter TXTs em PDFs
- Opcional, para quem prefere PDFs
