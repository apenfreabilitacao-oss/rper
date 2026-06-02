import docx
import re

def validar_manuscrito(caminho_docx, tipologia):
    doc = docx.Document(caminho_docx)
    relatorio = {"erros": [], "avisos": [], "conforme": []}
    
    # 1. Limites das Fontes (Fontes [1-6])
    limites = {
        "Artigo Original": {"palavras": 5000, "refs": 25},
        "Revisão de Literatura": {"palavras": 6000, "refs": 80},
        "Relato de Experiência": {"palavras": 3000, "refs": 15},
        "Perspetiva/Reflexão": {"palavras": 3000, "refs": 15},
        "Guidelines": {"palavras": 6000, "refs": 80}
    }

    # 2. Processamento de Texto
    texto_total = " ".join([p.text for p in doc.paragraphs])
    total_palavras = len(texto_total.split())
    
    # Validação de Metadados Tri-lingues (Fonte [7-9])
    for termo in ["Resumo", "Abstract", "Resumen"]:
        if termo.lower() not in texto_total.lower():
            relatorio["erros"].append(f"Falta o metadado obrigatório: {termo}")

    # 3. Verificação de Citações Vancouver (Fonte [10-12])
    # Procura formato: (número) em sobrescrito
    citacoes = re.findall(r"\(\d+\)", texto_total)
    if not citacoes:
        relatorio["erros"].append("Citações não detetadas no formato (n) sobrescrito")

    # 4. Verificação de Instrumentos Equator (Fonte [13])
    instrumentos = ["CONSORT", "STROBE", "PRISMA", "STARD", "COREQ", "SQUIRE"]
    if tipologia in ["Artigo Original", "Revisão de Literatura"]:
        if not any(inst in texto_total for inst in instrumentos):
            relatorio["erros"].append("Não foi identificado o instrumento do Equator Network na metodologia")

    return relatorio
