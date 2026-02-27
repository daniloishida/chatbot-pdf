"""
Exemplo de Uso do Chatbot PDF
Demonstra como usar o sistema de Q&A baseado em documentos
"""

from chatbot_pdf import ChatbotPDF
import json


def exemplo_uso_basico():
    """Exemplo básico de uso do chatbot."""
    
    print("=" * 70)
    print("🤖 EXEMPLO: USO BÁSICO DO CHATBOT PDF")
    print("=" * 70)
    
    # 1. Inicializar
    print("\n[1/4] Inicializando chatbot...")
    chatbot = ChatbotPDF(pdf_folder="inputs")
    
    # 2. Carregare documentos
    print("\n[2/4] Carregando documentos...")
    num_docs = chatbot.carregar_pdfs()
    print(f"     Carregados {num_docs} chunks de documentos")
    
    # 3. Criar índice
    print("\n[3/4] Criando índice vetorial...")
    chatbot.criar_indice()
    
    # 4. Responder perguntas
    print("\n[4/4] Respondendo perguntas...")
    
    perguntas = [
        "O que você sabe sobre machine learning?",
        "Como funciona a regressão linear?",
        "Qual é a importância do versionamento de modelos?"
    ]
    
    for pegunta in perguntas:
        print(f"\n{'─' * 70}")
        print(f"❓ {pegunta}")
        print(f"{'─' * 70}")
        
        resposta = chatbot.responder(pergunta, verbose=False)
        print(f"🤖 {resposta}\n")


def exemplo_busca_vetorial():
    """Demonstra a busca vetorial em ação."""
    
    print("\n" + "=" * 70)
    print("🔍 EXEMPLO: BUSCA VETORIAL")
    print("=" * 70)
    
    chatbot = ChatbotPDF(pdf_folder="inputs")
    
    # Carregar e indexar
    if not chatbot.carregar_indice():
        chatbot.carregar_pdfs()
        chatbot.criar_indice()
    
    # Exemplo de busca
    pergunta = "Como deployar um modelo?"
    print(f"\n🔎 Buscando por: '{pergunta}'")
    print(f"{'─' * 70}\n")
    
    resultados = chatbot.buscar_contexto(pergunta, top_k=3)
    
    for i, resultado in enumerate(resultados, 1):
        print(f"📄 Resultado {i}:")
        print(f"   Fonte: {resultado['source']}")
        print(f"   Similaridade: {resultado['score']:.2%}")
        print(f"   Trecho: {resultado['content'][:200]}...")
        print()


def exemplo_salvar_carregar_indice():
    """Demonstra como salvar e carregar índices em cache."""
    
    print("\n" + "=" * 70)
    print("💾 EXEMPLO: CACHE DE ÍNDICE")
    print("=" * 70)
    
    print("\n✅ Primeira execução: Criando índice...")
    chatbot1 = ChatbotPDF(pdf_folder="inputs")
    chatbot1.carregar_pdfs()
    chatbot1.criar_indice()
    chatbot1.salvar_indice("data/chatbot_index.pkl")
    
    print("\n✅ Segunda execução: Carregando índice do cache...")
    chatbot2 = ChatbotPDF(pdf_folder="inputs")
    if chatbot2.carregar_indice("data/chatbot_index.pkl"):
        print("   ⚡ Índice carregado do cache com sucesso!")


if __name__ == "__main__":
    """Executar exemplos."""
    
    # Descomente para rodar os exemplos:
    exemplo_uso_basico()
    # exemplo_busca_vetorial()
    # exemplo_salvar_carregar_indice()
