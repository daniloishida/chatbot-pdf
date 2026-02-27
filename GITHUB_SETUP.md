# 📤 Como Subir para o GitHub

## Passo 1: Inicializar Git

```bash
cd chatbot-pdf
git init
git config user.name "Seu Nome"
git config user.email "seu.email@example.com"
```

## Passo 2: Adicionar Arquivos

```bash
git add .
```

Para ver o que vai ser adicionado:
```bash
git status
```

## Passo 3: Primeiro Commit

```bash
git commit -m "Initial commit: Chatbot inteligente baseado em PDFs"
```

## Passo 4: Criar Repositório no GitHub

1. Ir para [github.com/new](https://github.com/new)
2. Nome: `chatbot-pdf` (ou seu nome preferido)
3. Descrição: "Chatbot inteligente que responde perguntas baseado em PDFs"
4. Público ✅ (para portfólio)
5. **Criar repositório**

NÃO marque "Initialize with README" (já temos um)

## Passo 5: Conectar Repositório Local ao Remoto

```bash
git remote add origin https://github.com/seu-usuario/chatbot-pdf.git
git branch -M main
git push -u origin main
```

Trocar `seu-usuario` pelo seu usuário do GitHub

## Passo 6: Confirmar Upload

Abrir [github.com/seu-usuario/chatbot-pdf](https://github.com/seu-usuario/chatbot-pdf) e verificar se os arquivos estão lá!

---

## ✨ Após Upload

### Adicionar Badge ao README

```markdown
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![GitHub stars](https://img.shields.io/github/stars/seu-usuario/chatbot-pdf.svg?style=social)](https://github.com/seu-usuario/chatbot-pdf)
```

### Adicionar Tópicos

Na página do repositório, adicionar tópicos (topics):
- `chatbot`
- `llm`
- `nlp`
- `machine-learning`
- `faiss`
- `streamlit`
- `openai`

### Ativar GitHub Pages (Opcional)

Para documentação website:

1. Settings → Pages
2. Source: Deploy from a branch
3. Branch: main
4. Folder: / (root)
5. Save

---

## 🔄 Atualizações Futuras

Para fazer push de atualizações:

```bash
git add .
git commit -m "Descrição da mudança"
git push origin main
```

---

**Pronto! Seu projeto está no GitHub! 🎉**

Compartilhe o link: 
```
https://github.com/seu-usuario/chatbot-pdf
```
