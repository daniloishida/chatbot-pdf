"""
Script para converter arquivos .txt em PDFs
Útil para preparar documentos para o chatbot
"""

import os
from pathlib import Path

try:
    from reportlab.lib.pagesizes import A4
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
    from reportlab.lib.styles import ParagraphStyle
    from reportlab.lib.units import inch
    REPORTLAB_AVAILABLE = True
except ImportError:
    REPORTLAB_AVAILABLE = False
    print("⚠️  reportlab não instalado. Para converter TXTs em PDFs, instale:")
    print("    pip install reportlab")


def criar_pdf_de_texto(arquivo_txt: str, pasta_saida: str = "inputs") -> None:
    """
    Converte arquivo .txt em PDF.
    
    Args:
        arquivo_txt: Caminho do arquivo .txt
        pasta_saida: Pasta onde salvar o PDF
    """
    if not REPORTLAB_AVAILABLE:
        return
    
    Path(pasta_saida).mkdir(exist_ok=True)
    
    # Preparar nomes
    nome_base = Path(arquivo_txt).stem
    pdf_path = os.path.join(pasta_saida, f"{nome_base}.pdf")
    
    # Ler conteúdo
    with open(arquivo_txt, 'r', encoding='utf-8') as f:
        conteudo = f.read()
    
    # Criar PDF
    doc = SimpleDocTemplate(pdf_path, pagesize=A4)
    story = []
    
    # Estilo de parágrafo
    estilo = ParagraphStyle(
        'Normal',
        fontSize=11,
        leading=16,
        alignment=4,  # Justificado
        encoding='utf-8'
    )
    
    # Separar em parágrafos
    for paragrafo in conteudo.split('\n'):
        if paragrafo.strip():
            try:
                p = Paragraph(paragrafo.strip(), estilo)
                story.append(p)
                story.append(Spacer(1, 0.1*inch))
            except Exception as e:
                print(f"⚠️  Erro ao processar parágrafo: {e}")
    
    # Gerar PDF
    try:
        doc.build(story)
        print(f"✅ PDF criado: {pdf_path}")
    except Exception as e:
        print(f"❌ Erro ao criar PDF: {e}")


def converter_todos_txts(pasta: str = "inputs") -> int:
    """
    Converte todos os arquivos .txt de uma pasta em PDFs.
    
    Args:
        pasta: Pasta com arquivos .txt
        
    Returns:
        Número de PDFs criados
    """
    contador = 0
    
    for arquivo in Path(pasta).glob("*.txt"):
        print(f"Processando: {arquivo.name}")
        criar_pdf_de_texto(str(arquivo), pasta)
        contador += 1
    
    return contador


if __name__ == "__main__":
    print("=" * 50)
    print("📄 Convertendo TXTs em PDFs")
    print("=" * 50)
    
    if REPORTLAB_AVAILABLE:
        num_pdfs = converter_todos_txts("inputs")
        print(f"\n✅ {num_pdfs} PDFs criados com sucesso!")
    else:
        print("⚠️  reportlab não disponível")
