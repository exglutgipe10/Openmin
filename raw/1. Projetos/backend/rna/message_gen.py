"""
message_gen.py — RNA Message Generator
Gera mensagens WhatsApp personalizadas baseado nos dados do analyzer.

Template da mensagem:
Olá [NOME]! Tudo bem?
Aqui é da [EMPRESA]. Vi que vocês estão em [CIDADE] e fiz uma análise da presença digital de ópticas na região.
[ARGUMENTO_PERSONALIZADO]
Em 90 dias, consigo ajudar vocês a aparecer muito melhor para quem busca óculos ou lentes na região.
Tem 5 minutos essa semana para uma conversa rápida?
Abs, [NOME_REM]

Autor: RNA v1.0
"""

from typing import Dict


# Configurações (ajustar conforme necessidade)
CONFIG = {
    "empresa": "Spartana",
    "nome_rem": "Will",
    "telefone_rem": "+55",
}


def generate_message(optica_data: dict, analyzer_result: dict) -> dict:
    """
    Função principal: gera mensagem personalizada para uma óptica.

    Args:
        optica_data: dict com dados da óptica (nome, telefone, cidade)
        analyzer_result: dict output do analyzer.py

    Returns:
        dict com:
        - lead_id (str)
        - nome_otica (str)
        - telefone (str)
        - cidade (str)
        - score_calor (int)
        - argumento (str)
        - dor_identificada (str)
        - mensagem_personalizada (str)
    """
    nome = optica_data.get("nome", "")
    telefone = optica_data.get("telefone", "")
    cidade = optica_data.get("cidade", "")

    score = analyzer_result.get("score_calor", 0)
    argumento = analyzer_result.get("argumento_personalizado", "")
    dores = analyzer_result.get("dores", [])
    dor_principal = dores[0] if dores else "presença digital"

    # Construir mensagem
    mensagem = f"""Olá {nome}! Tudo bem?

Aqui é da {CONFIG['empresa']}. Vi que vocês estão em {cidade} e fiz uma análise da presença digital de ópticas na região.

{argumento}

Em 90 dias, consigo ajudar vocês a aparecer muito melhor para quem busca óculos ou lentes na região.

Tem 5 minutos essa semana para uma conversa rápida?

Abs,
{CONFIG['nome_rem']}"""

    result = {
        "lead_id": f"{nome[:20]}_{cidade[:10]}".replace(" ", "_"),
        "nome_otica": nome,
        "telefone": telefone,
        "cidade": cidade,
        "score_calor": score,
        "argumento": argumento,
        "dor_identificada": dor_principal,
        "mensagem_personalizada": mensagem,
    }

    print(f"[MSG_GEN] Mensagem gerada para {nome} | Score: {score} | Dor: {dor_principal[:50]}...")

    return result


if __name__ == "__main__":
    # Teste
    test_optica = {
        "nome": "Ótica Bom Te Ver",
        "telefone": "5531993884183",
        "cidade": "Belo Horizonte",
    }
    test_analyzer = {
        "score_calor": 8,
        "dores": ["Ótica Bom Te Ver não aparece bem no Google — quase invisível para quem busca óculos na região"],
        "argumento_personalizado": "7 de 10 ópticas em Belo Horizonte não aparecem bem no Google. Vi que a Ótica Bom Te Ver tem apenas 15 avaliações. Conseguimos ajudar ópticas como a sua a aparecer muito melhor.",
    }
    result = generate_message(test_optica, test_analyzer)
    print(result["mensagem_personalizada"])