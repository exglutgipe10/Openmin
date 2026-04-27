"""
scraper.py — RNA Scraper
Coleta dados da presença digital de cada óptica:
- Google Maps (ratings, reviews count)
- Site da óptica (tecnologia detectada)
- Instagram (existência, bio)

Autor: RNA v1.0
Dependência: beautifulsoup4, requests, lxml
"""

import time
import re
from typing import Optional
import requests
from bs4 import BeautifulSoup


# Rate limiting: 1 request por 3 segundos
_DELAY = 3


def _delay():
    time.sleep(_DELAY)


def _get_headers():
    """Headers mimicking browser to avoid blocking."""
    return {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
        "Accept-Language": "pt-BR,pt;q=0.9",
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    }


def _search_google_maps(nome: str, cidade: str) -> dict:
    """
    Busca informações no Google Maps via search HTML.
    Retorna dict com google_ratings, google_reviews_count.
    """
    defaults = {"google_ratings": None, "google_reviews_count": None}

    try:
        query = f"{nome} {cidade} Google"
        url = f"https://www.google.com/search?q={requests.utils.quote(query)}"
        response = requests.get(url, headers=_get_headers(), timeout=10)
        _delay()

        if response.status_code != 200:
            return defaults

        soup = BeautifulSoup(response.text, "lxml")

        # Tentar encontrar rating (ex: "4,5" ou "4.5")
        rating_match = re.search(r'(\d[.,]\d)\s*(?:★|estrelas)', soup.text)
        google_ratings = float(rating_match.group(1).replace(",", ".")) if rating_match else None

        # Tentar encontrar número de avaliações (ex: "127 avaliações")
        reviews_match = re.search(r'(\d[\d.,]*)\s*(?:avaliaç|review)', soup.text, re.IGNORECASE)
        google_reviews_count = int(re.sub(r"[^\d]", "", reviews_match.group(1))) if reviews_match else None

        return {
            "google_ratings": google_ratings,
            "google_reviews_count": google_reviews_count,
        }
    except Exception as e:
        print(f"  [WARN] Google Maps search failed for {nome}: {e}")
        return defaults


def _check_website(nome: str) -> dict:
    """
    Verifica existência de site e tenta detectar tecnologia.
    Retorna dict com website_exists, site_tech.
    """
    defaults = {"website_exists": False, "site_tech": None}

    try:
        # Buscar site via Google
        query = f"{nome} site:"
        url = f"https://www.google.com/search?q={requests.utils.quote(query)}"
        response = requests.get(url, headers=_get_headers(), timeout=10)
        _delay()

        if response.status_code != 200:
            return defaults

        soup = BeautifulSoup(response.text, "lxml")

        # Procurar URL na results
        site_url = None
        for link in soup.find_all("a", href=True):
            href = link["href"]
            if "url?q=" in href and not "google" in href:
                site_url = re.search(r"url&q=([^&]+)", href)
                if site_url:
                    site_url = requests.utils.unquote(site_url.group(1))
                    break

        if not site_url:
            return defaults

        # Verificar tecnologia do site
        site_tech = _detect_tech(site_url)
        return {"website_exists": True, "site_tech": site_tech}
    except Exception as e:
        print(f"  [WARN] Website check failed for {nome}: {e}")
        return defaults


def _detect_tech(url: str) -> Optional[str]:
    """
    Detecta tecnologia do site (Wix, WordPress, Shopify, etc).
    """
    try:
        response = requests.get(url, headers=_get_headers(), timeout=10, allow_redirects=True)
        html = response.text.lower()

        if "wix.com" in html or "/wix/" in html:
            return "Wix"
        elif "wp-content" in html or "wordpress" in html:
            return "WordPress"
        elif "shopify" in html or "myshopify" in html:
            return "Shopify"
        elif "squarespace" in html:
            return "Squarespace"
        elif "wixpress" in html:
            return "Wix"
        else:
            return "Outro"
    except Exception:
        return None


def _check_instagram(nome: str) -> dict:
    """
    Verifica existência de Instagram da óptica.
    Retorna dict com instagram_exists, instagram_bio.
    """
    defaults = {"instagram_exists": False, "instagram_bio": None}

    try:
        # Buscar Instagram via Google
        query = f"{nome} Instagram"
        url = f"https://www.google.com/search?q={requests.utils.quote(query)}"
        response = requests.get(url, headers=_get_headers(), timeout=10)
        _delay()

        if response.status_code != 200:
            return defaults

        soup = BeautifulSoup(response.text, "lxml")

        # Procurar link do Instagram nos results
        for link in soup.find_all("a", href=True):
            href = link["href"]
            if "instagram.com" in href and not "google" in href:
                # Encontrou Instagram
                return {"instagram_exists": True, "instagram_bio": None}  # Bio requer scraping adicional

        return defaults
    except Exception as e:
        print(f"  [WARN] Instagram check failed for {nome}: {e}")
        return defaults


def scrape_optica(nome: str, cidade: str) -> dict:
    """
    Função principal: coleta todos os dados de presença digital de uma óptica.

    Args:
        nome: Nome da óptica
        cidade: Cidade da óptica

    Returns:
        dict com campos:
        - nome, cidade (eco dos inputs)
        - google_ratings (float ou None)
        - google_reviews_count (int ou None)
        - website_exists (bool)
        - site_tech (str ou None)
        - instagram_exists (bool)
        - instagram_bio (str ou None)
        - scraping_success (bool)
    """
    print(f"[RNA] Scraping: {nome} ({cidade})")

    gm_data = _search_google_maps(nome, cidade)
    site_data = _check_website(nome)
    ig_data = _check_instagram(nome)

    result = {
        "nome": nome,
        "cidade": cidade,
        "google_ratings": gm_data["google_ratings"],
        "google_reviews_count": gm_data["google_reviews_count"],
        "website_exists": site_data["website_exists"],
        "site_tech": site_data["site_tech"],
        "instagram_exists": ig_data["instagram_exists"],
        "instagram_bio": ig_data["instagram_bio"],
        "scraping_success": True,
    }

    print(f"  -> Ratings: {result['google_ratings']}, Reviews: {result['google_reviews_count']}, "
          f"Site: {result['website_exists']} ({result['site_tech']}), "
          f"IG: {result['instagram_exists']}")

    return result


if __name__ == "__main__":
    # Teste rápido com uma óptica
    test = scrape_optica("Ótica Bom Te Ver", "Belo Horizonte")
    print(test)