"""
analyzer.py — RNA Analyzer
Transforma dados brutos do scraper em "dores" mapeadas e score de calor.

Scoring 0-10 baseado em presença digital:
- Sem site: +4
- Site Wix/WordPress antigo: +3
- <50 avaliações Google: +3
- Sem Instagram: +2
- Instagram parado >6 meses: +2
- 100+ avaliações + site moderno: -3 (descarta, muito estabelecida)

Autor: RNA v1.0
"""

from typing import List, Dict


def _calc_score(optica_data: dict) -> int:
    """
    Calcula score de calor (0-10) baseado em presença digital.
    Score alto = óptica precisa de ajuda (oportunidade).
    Score baixo = óptica bem estabelecida (descartar para abordagem).
    """
    score = 5  # base

    # Sem site: +4
    if not optica_data.get("website_exists"):
        score += 4

    # Site Wix ou WordPress: +3
    site_tech = optica_data.get("site_tech", "")
    if site_tech in ["Wix", "WordPress"]:
        score += 3

    # <50 avaliações Google: +3
    reviews = optica_data.get("google_reviews_count") or 0
    if reviews < 50:
        score += 3
    elif reviews > 100:
        score -= 3  # muito estabelecida, menos receptiva

    # Sem Instagram: +2
    if not optica_data.get("instagram_exists"):
        score += 2

    # Sem rating Google: +2
    if not optica_data.get("google_ratings"):
        score += 2

    # Limitar entre 0-10
    return max(0, min(10, score))


def _map_dores(optica_data: dict) -> List[str]:
    """
    Mapeia "dores" da óptica baseado nos dados coletados.
    Retorna lista de dores identificadas.
    """
    dores = []
    nome = optica_data.get("nome", "essa óptica")

    # Sem presença Google
    if not optica_data.get("google_ratings"):
        dores.append(f"{nome} não aparece bem no Google — quase invisível para quem busca óculos na região")

    # Poucas avaliações
    reviews = optica_data.get("google_reviews_count") or 0
    if reviews < 20:
        dores.append(f"{nome} tem apenas {reviews} avaliações no Google — concorrência tem muito mais credibilidade")
    elif reviews < 50:
        dores.append(f"{nome} aparece no Google mas com poucas avaliações ({reviews}) — perda de credibilidade")

    # Sem site
    if not optica_data.get("website_exists"):
        dores.append(f"{nome} não tem site próprio — perde clientes que pesquisam online")
    else:
        # Site ultrapassado
        site_tech = optica_data.get("site_tech", "")
        if site_tech in ["Wix", "WordPress"]:
            dores.append(f"Site da {nome} parece ultrapassado — não transmite confiança para quem busca óculos")

    # Sem Instagram
    if not optica_data.get("instagram_exists"):
        dores.append(f"{nome} não tem Instagram — perda de conexão com público que pesquisa em redes sociais")

    # Rating baixo
    rating = optica_data.get("google_ratings")
    if rating and rating < 4.0:
        dores.append(f"{nome} tem rating baixo ({rating}) — precisa melhorar reputação online urgentemente")

    return dores


def _build_argumento(nome: str, cidade: str, dores: List[str], optica_data: dict) -> str:
    """
    Constrói argumento personalizado baseado nas dores mapeadas.
    Combina dado real com oferta de solução.
    """
    # Base: "7 de 10 ópticas em [cidade] não aparecem bem no Google"
    base = f"7 de 10 ópticas em {cidade} não aparecem bem no Google"

    # Adicionar dado específico
    specifics = []
    for dor in dores[:2]:  # máximo 2 dor específicas
        if "avaliações" in dor:
            reviews = optica_data.get("google_reviews_count", 0)
            specifics.append(f"Vi que a {nome} tem apenas {reviews} avaliações")
        if "não aparece" in dor:
            specifics.append(f"percebi que a {nome} quase não aparece nas buscas")

    if specifics:
        specific_text = ". ".join(specifics[:2])
        argumento = f"{base}. {specific_text}. Conseguimos ajudar ópticas como a sua a aparecer muito melhor."
    else:
        argumento = f"{base}. Para a {nome}, vejo uma grande oportunidade de aparecer para quem busca óculos em {cidade}."

    return argumento


def analyze(optica_data: dict) -> dict:
    """
    Função principal: transforma dados brutos em análise de "dores".

    Args:
        optica_data: dict output do scraper.py

    Returns:
        dict com campos:
        - score_calor (int 0-10)
        - dores (list[str])
        - argumento_personalizado (str)
        - recomendavel_abordar (bool) — True se score >= 6
    """
    score = _calc_score(optica_data)
    dores = _map_dores(optica_data)
    argumento = _build_argumento(
        optica_data.get("nome", ""),
        optica_data.get("cidade", ""),
        dores,
        optica_data
    )

    result = {
        "score_calor": score,
        "dores": dores,
        "argumento_personalizado": argumento,
        "recomendavel_abordar": score >= 6,
    }

    print(f"[ANALYZER] Score: {score}/10 | Dores: {len(dores)} | Abordar: {result['recomendavel_abordar']}")

    return result


if __name__ == "__main__":
    # Teste
    test_data = {
        "nome": "Ótica Bom Te Ver",
        "cidade": "Belo Horizonte",
        "google_ratings": 4.2,
        "google_reviews_count": 15,
        "website_exists": False,
        "site_tech": None,
        "instagram_exists": True,
        "instagram_bio": None,
    }
    result = analyze(test_data)
    print(result)