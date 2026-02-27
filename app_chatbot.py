"""
Interface Web para Chatbot PDF usando Streamlit
Execute com: streamlit run app_chatbot.py
"""

import streamlit as st
from chatbot_pdf import ChatbotPDF
from pathlib import Path
import os


st.set_page_config(
    page_title="🤖 Chatbot PDF",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        color: #FF6B6B;
        text-align: center;
        margin-bottom: 1rem;
    }
    .info-box {
        background-color: #E8F4F8;
        padding: 1rem;
        border-radius: 0.5rem;
        margin-bottom: 1rem;
    }
    .success-box {
        background-color: #D4EDDA;
        padding: 1rem;
        border-radius: 0.5rem;
        margin-bottom: 1rem;
    }
</style>
""", unsafe_allow_html=True)

# Título
st.markdown("<div class='main-header'>🤖 Chatbot Inteligente baseado em PDFs</div>", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.header("⚙️ Configurações")
    
    # Info
    st.markdown("### 📌 Sobre")
    st.info("""
    Este é um chatbot inteligente que responde perguntas baseado no 
    conteúdo de seus PDFs. Utiliza busca vetorial e IA para gerar 
    respostas contextualizadas.
    """)
    
    # Configurações
    pdf_folder = st.text_input(
        "📁 Pasta de PDFs:",
        value="inputs",
        help="Coloque seus PDFs aqui"
    )
    
    top_k = st.slider(
        "🔍 Documentos a considerar:",
        min_value=1,
        max_value=10,
        value=3,
        help="Quantos chunks relevantes usar para responder"
    )
    
    st.divider()
    
    # Status
    st.markdown("### 📊 Status")
    if "chatbot" in st.session_state:
        chatbot = st.session_state.chatbot
        if chatbot.index is not None:
            st.success(f"✅ {len(chatbot.documents)} chunks indexados")
        else:
            st.warning("⚠️ Índice não criado")
    else:
        st.info("ℹ️ Clique em 'Inicializar' para começar")

# Main content
col1, col2 = st.columns([2, 1])

with col2:
    st.header("🚀 Controles")
    
    if st.button("🔄 Inicializar Chatbot", key="init", use_container_width=True):
        with st.spinner("Iniciando chatbot..."):
            chatbot = ChatbotPDF(pdf_folder=pdf_folder)
            
            # Tentar carregar índice em cache
            if not chatbot.carregar_indice():
                num_docs = chatbot.carregar_pdfs()
                
                if num_docs == 0:
                    st.error(f"❌ Nenhum arquivo encontrado em '{pdf_folder}'")
                    st.info("💡 Crie ou copie PDFs para a pasta indicada")
                else:
                    chatbot.criar_indice()
                    chatbot.salvar_indice()
                    st.success(f"✅ {num_docs} documentos indexados!")
            else:
                st.success("✅ Índice carregado do cache!")
            
            st.session_state.chatbot = chatbot
    
    if st.button("💾 Salvar Índice", key="save", use_container_width=True):
        if "chatbot" in st.session_state:
            st.session_state.chatbot.salvar_indice()
            st.success("✅ Índice salvo!")
        else:
            st.warning("⚠️ Inicialize o chatbot primeiro")
    
    if st.button("🗑️ Limpar Cache", key="clear", use_container_width=True):
        st.session_state.clear()
        st.rerun()

with col1:
    st.header("💬 Chat")
    
    # Verificar se chatbot está inicializado
    if "chatbot" not in st.session_state:
        st.info("👉 Clique em 'Inicializar Chatbot' para começar")
    else:
        chatbot = st.session_state.chatbot
        
        if chatbot.index is None:
            st.error("❌ Índice não foi criado. Verifique a pasta de PDFs.")
        else:
            # Histórico de chat
            if "messages" not in st.session_state:
                st.session_state.messages = []
            
            # Exibir histórico
            for message in st.session_state.messages:
                with st.chat_message(message["role"], avatar=message.get("avatar", "👤")):
                    st.markdown(message["content"])
            
            # Input do usuário
            pergunta = st.chat_input(
                "Faça uma pergunta sobre os documentos...",
                placeholder="Ex: O que é Machine Learning?"
            )
            
            if pergunta:
                # Adicionar pergunta ao histórico
                st.session_state.messages.append({
                    "role": "user",
                    "content": pergunta,
                    "avatar": "👤"
                })
                
                # Exibir pergunta
                with st.chat_message("user", avatar="👤"):
                    st.markdown(pergunta)
                
                # Gerar resposta
                with st.spinner("🤔 Pensando..."):
                    resposta = chatbot.responder(pergunta, verbose=False)
                
                # Adicionar resposta ao histórico
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": resposta,
                    "avatar": "🤖"
                })
                
                # Exibir resposta
                with st.chat_message("assistant", avatar="🤖"):
                    st.markdown(resposta)

# Footer
st.divider()
st.markdown("""
<div style='text-align: center; color: #666;'>
    <small>
    🤖 Chatbot PDF v1.0 | Desenvolvido com Streamlit, Sentence-Transformers e FAISS<br>
    📚 Documentação: <a href='https://github.com/daniloishida/chatbot-pdf'>GitHub</a>
    </small>
</div>
""", unsafe_allow_html=True)
