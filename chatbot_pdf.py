"""
🤖 Chatbot Baseado em Conteúdo de PDFs
Sistema inteligente de Q&A com busca vetorial
"""

import os
import numpy as np
import json
from pathlib import Path
from typing import List, Tuple, Dict, Optional
import pickle

# PDF Processing
import PyPDF2
import pdfplumber

# Embeddings & Vector Search
from sentence_transformers import SentenceTransformer
import faiss

# LLM & AI
try:
    from openai import OpenAI
    OPENAI_AVAILABLE = True
except ImportError:
    OPENAI_AVAILABLE = False

from dotenv import load_dotenv
import re


class ChatbotPDF:
    """
    Chatbot inteligente que responde perguntas baseadas no conteúdo de PDFs.
    
    Características:
    - Extração de texto de PDFs
    - Busca vetorial com FAISS
    - Geração de respostas com IA
    - Armazenamento de índices em cache
    """
    
    def __init__(self, pdf_folder: str = "inputs", model_name: str = "sentence-transformers/all-MiniLM-L6-v2"):
        """
        Inicializa o chatbot.
        
        Args:
            pdf_folder: Caminho da pasta com PDFs
            model_name: Modelo para embeddings
        """
        self.pdf_folder = pdf_folder
        self.documents = []
        self.embeddings = None
        self.index = None
        self.model = SentenceTransformer(model_name)
        self.chunk_size = 500  # caracteres por chunk
        self.chunk_overlap = 100
        
        # Configurar OpenAI se disponível
        load_dotenv()
        self.openai_client = None
        if OPENAI_AVAILABLE and os.getenv("OPENAI_API_KEY"):
            self.openai_client = OpenAI()
        
        print(f"✅ Chatbot inicializado com modelo: {model_name}")
    
    def extrair_texto_pdf(self, pdf_path: str) -> str:
        """
        Extrai texto de um PDF.
        
        Args:
            pdf_path: Caminho do PDF
            
        Returns:
            Texto extraído do PDF
        """
        try:
            texto_completo = ""
            
            # Tentar com pdfplumber primeiro (melhor para PDFs com layout complexo)
            try:
                with pdfplumber.open(pdf_path) as pdf:
                    for page in pdf.pages:
                        texto_completo += page.extract_text() or ""
                    return texto_completo
            except Exception:
                # Fallback para PyPDF2
                with open(pdf_path, 'rb') as arquivo:
                    leitor = PyPDF2.PdfReader(arquivo)
                    for pagina in leitor.pages:
                        texto_completo += pagina.extract_text() or ""
                    return texto_completo
                    
        except Exception as e:
            print(f"❌ Erro ao extrair PDF {pdf_path}: {e}")
            return ""
    
    def dividir_em_chunks(self, texto: str, chunk_size: int = None, overlap: int = None) -> List[str]:
        """
        Divide o texto em chunks para melhor indexação.
        
        Args:
            texto: Texto a dividir
            chunk_size: Tamanho de cada chunk
            overlap: Sobreposição entre chunks
            
        Returns:
            Lista de chunks
        """
        if chunk_size is None:
            chunk_size = self.chunk_size
        if overlap is None:
            overlap = self.chunk_overlap
        
        chunks = []
        start = 0
        
        while start < len(texto):
            end = start + chunk_size
            chunks.append(texto[start:end])
            start = end - overlap
        
        return chunks
    
    def carregar_pdfs(self) -> int:
        """
        Carrega todos os PDFs da pasta.
        
        Returns:
            Número de documentos carregados
        """
        print(f"\n📂 Carregando PDFs da pasta '{self.pdf_folder}'...")
        
        # Criar pasta se não existir
        Path(self.pdf_folder).mkdir(exist_ok=True)
        
        self.documents = []
        pdf_files = list(Path(self.pdf_folder).glob("*.pdf"))
        
        if not pdf_files:
            print(f"⚠️  Nenhum PDF encontrado em '{self.pdf_folder}'")
            return 0
        
        for pdf_path in pdf_files:
            print(f"  📄 Processando: {pdf_path.name}")
            texto = self.extrair_texto_pdf(str(pdf_path))
            
            if texto:
                # Dividir em chunks
                chunks = self.dividir_em_chunks(texto)
                
                for i, chunk in enumerate(chunks):
                    # Limpar texto
                    chunk_limpo = " ".join(chunk.split())
                    if len(chunk_limpo) > 50:  # Evitar chunks muito pequenos
                        self.documents.append({
                            "source": pdf_path.name,
                            "chunk_id": i,
                            "content": chunk_limpo
                        })
        
        print(f"✅ {len(self.documents)} chunks de texto carregados\n")
        return len(self.documents)
    
    def criar_indice(self) -> None:
        """
        Cria índice FAISS com embeddings dos documentos.
        """
        if not self.documents:
            print("❌ Nenhum documento carregado. Execute carregar_pdfs() primeiro.")
            return
        
        print(f"🔍 Criando embeddings para {len(self.documents)} chunks...")
        
        # Gerar embeddings
        textos = [doc["content"] for doc in self.documents]
        self.embeddings = self.model.encode(textos, show_progress_bar=True)
        
        # Criar índice FAISS
        self.index = faiss.IndexFlatL2(self.embeddings.shape[1])
        self.index.add(self.embeddings.astype(np.float32))
        
        print(f"✅ Índice criado com sucesso (dimensão: {self.embeddings.shape[1]})")
    
    def buscar_contexto(self, pergunta: str, top_k: int = 3) -> List[Dict]:
        """
        Busca os chunks mais relevantes para uma pergunta.
        
        Args:
            pergunta: Pergunta do usuário
            top_k: Número de resultados a retornar
            
        Returns:
            Lista com chunks e scores relevantes
        """
        if self.index is None:
            return []
        
        # Gerar embedding da pergunta
        query_embedding = self.model.encode([pergunta])
        
        # Buscar
        distances, indices = self.index.search(query_embedding.astype(np.float32), top_k)
        
        resultados = []
        for idx, distance in zip(indices[0], distances[0]):
            if idx < len(self.documents):
                resultados.append({
                    "source": self.documents[idx]["source"],
                    "content": self.documents[idx]["content"],
                    "score": float(1 / (1 + distance))  # Converter distância para score de similaridade
                })
        
        return resultados
    
    def gerar_resposta_com_ia(self, pergunta: str, contexto: List[Dict]) -> str:
        """
        Gera resposta usando IA (OpenAI ou fallback).
        
        Args:
            pergunta: Pergunta do usuário
            contexto: Chunks relevantes encontrados
            
        Returns:
            Resposta gerada
        """
        if not contexto:
            return "❌ Desculpe, não encontrei informações relevantes nos documentos. Tente outra pergunta."
        
        # Preparar contexto
        texto_contexto = "\n\n".join([
            f"[{ctx['source']}]\n{ctx['content']}" 
            for ctx in contexto
        ])
        
        # Usar OpenAI se disponível
        if self.openai_client:
            try:
                response = self.openai_client.chat.completions.create(
                    model="gpt-3.5-turbo",
                    messages=[
                        {
                            "role": "system",
                            "content": """Você é um assistente inteligente que responde perguntas baseado em 
                            documentos PDF fornecidos. Sempre cite a fonte do documento de onde você tirou a informação.
                            Se não encontrar a resposta nos documentos, seja honesto e diga que não tem essa informação."""
                        },
                        {
                            "role": "user",
                            "content": f"""Baseado no seguinte contexto dos documentos:

{texto_contexto}

Responda a pergunta: {pergunta}

Cite sempre a fonte da informação."""
                        }
                    ],
                    temperature=0.7,
                    max_tokens=500
                )
                return response.choices[0].message.content
                
            except Exception as e:
                print(f"⚠️  Erro ao usar OpenAI: {e}")
                return self.gerar_resposta_simples(pergunta, contexto)
        else:
            return self.gerar_resposta_simples(pergunta, contexto)
    
    def gerar_resposta_simples(self, pergunta: str, contexto: List[Dict]) -> str:
        """
        Gera resposta simples sem IA (fallback).
        """
        response = "📚 Com base nos documentos encontrados:\n\n"
        
        for i, ctx in enumerate(contexto, 1):
            response += f"**Documento {i}: {ctx['source']}**\n"
            response += f"Relevância: {ctx['score']:.2%}\n"
            response += f"Trecho: {ctx['content'][:300]}...\n\n"
        
        response += f"\n💡 *Para uma resposta mais inteligente, configure sua chave OpenAI em .env*"
        return response
    
    def responder(self, pergunta: str, verbose: bool = True) -> str:
        """
        Responde uma pergunta baseada nos PDFs carregados.
        
        Args:
            pergunta: Pergunta do usuário
            verbose: Mostrar processo de busca
            
        Returns:
            Resposta gerada
        """
        if self.index is None:
            return "❌ Índice não criado. Execute criar_indice() primeiro."
        
        if verbose:
            print(f"\n🤔 Pergunta: {pergunta}")
        
        # Buscar contexto
        contexto = self.buscar_contexto(pergunta, top_k=3)
        
        if verbose and contexto:
            print(f"✅ Encontrados {len(contexto)} documentos relevantes")
        
        # Gerar resposta
        resposta = self.gerar_resposta_com_ia(pergunta, contexto)
        
        return resposta
    
    def salvar_indice(self, filepath: str = "data/chatbot_index.pkl") -> None:
        """
        Salva o índice FAISS para reutilização.
        """
        Path(filepath).parent.mkdir(exist_ok=True)
        
        dados = {
            "documents": self.documents,
            "embeddings": self.embeddings,
            "index": self.index
        }
        
        with open(filepath, 'wb') as f:
            pickle.dump(dados, f)
        
        print(f"✅ Índice salvo em {filepath}")
    
    def carregar_indice(self, filepath: str = "data/chatbot_index.pkl") -> bool:
        """
        Carrega um índice FAISS previamente salvo.
        """
        if not Path(filepath).exists():
            return False
        
        with open(filepath, 'rb') as f:
            dados = pickle.load(f)
        
        self.documents = dados["documents"]
        self.embeddings = dados["embeddings"]
        self.index = dados["index"]
        
        print(f"✅ Índice carregado de {filepath}")
        return True


def main():
    """
    Exemplo de uso do chatbot.
    """
    print("=" * 60)
    print("🤖 CHATBOT BASEADO EM PDFs")
    print("=" * 60)
    
    # Inicializar chatbot
    chatbot = ChatbotPDF(pdf_folder="inputs")
    
    # Tentar carregar índice em cache
    if not chatbot.carregar_indice():
        # Se não existir, criar novo
        chatbot.carregar_pdfs()
        chatbot.criar_indice()
        chatbot.salvar_indice()
    
    # Chat interativo
    print("\n💬 MODO CHAT INTERATIVO")
    print("Digite 'sair' para encerrar\n")
    
    while True:
        pergunta = input("Você: ").strip()
        
        if pergunta.lower() in ['sair', 'exit', 'quit']:
            print("\n👋 Até logo!")
            break
        
        if not pergunta:
            continue
        
        resposta = chatbot.responder(pergunta)
        print(f"\n🤖 Assistente:\n{resposta}\n")
        print("-" * 60)


if __name__ == "__main__":
    main()
