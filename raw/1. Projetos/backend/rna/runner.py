"""
runner.py — RNA Runner
Orquestra o fluxo completo: CSV -> scrape -> analyze -> generate -> output

Usage:
    python runner.py

Output:
    backend/rna/output/mensagens_personalizadas.csv

Autor: RNA v1.0
"""

import csv
import os
import sys

# Import local modules
from scraper import scrape_optica
from analyzer import analyze
from message_gen import generate_message


# Config
LEADS_CSV = "E:/AI/Spartano/leads_envio.csv"
OUTPUT_CSV = "E:/AI/Spartano/Openmind/raw/1. Projetos/backend/rna/output/mensagens_personalizadas.csv"
TEST_MODE = True  # True = only 3 leads, False = all leads
TEST_COUNT = 3


def load_leads(csv_path: str, limit: int = None) -> list:
    """Load leads from CSV file."""
    leads = []
    with open(csv_path, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for i, row in enumerate(reader):
            if limit and i >= limit:
                break
            leads.append(row)
    print(f"[RUNNER] Loaded {len(leads)} leads from {csv_path}")
    return leads


def save_output(results: list, output_path: str):
    """Save results to CSV."""
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    fieldnames = ["lead_id", "nome_otica", "telefone", "cidade", "score_calor",
                  "argumento", "dor_identificada", "mensagem_personalizada"]

    with open(output_path, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(results)

    print(f"[RUNNER] Saved {len(results)} results to {output_path}")


def run_pipeline(leads: list, test_mode: bool = True):
    """
    Executa pipeline completo para cada lead:
    1. scrape_optica -> dados brutos
    2. analyze -> dores + score
    3. generate_message -> mensagem personalizada
    """
    results = []

    for i, lead in enumerate(leads):
        nome = lead.get("nome", "").strip()
        telefone = lead.get("telefone", "").strip()
        cidade = lead.get("cidade", "").strip()

        print(f"\n[RUNNER] Processing {i+1}/{len(leads)}: {nome}")

        # Step 1: Scrape
        optica_data = scrape_optica(nome, cidade)

        # Step 2: Analyze
        analyzer_result = analyze(optica_data)

        # Step 3: Generate message
        msg_result = generate_message(lead, analyzer_result)
        results.append(msg_result)

        print(f"  -> Score: {msg_result['score_calor']} | Mensagem: {msg_result['mensagem_personalizada'][:60]}...")

    return results


def compare_generic_vs_personalized(lead: dict, personalized_msg: str):
    """Mostra comparacao entre mensagem generica e personalizada."""
    generic = f"Ola {lead['nome']}! Tudo bem? 7 de 10 opticas em {lead['cidade']} nao aparecem bem no Google - voce aparece quase invisivel. Conseguimos te colocar em evidencia. Em 90 dias, consigo te ajudar. Tem 5 minutos?"

    print("\n" + "="*60)
    print("[COMPARACAO] Generica vs Personalizada")
    print("="*60)
    print("\n[GENERICA]:")
    print(generic)
    print("\n[PERSONALIZADA]:")
    print(personalized_msg)
    print("="*60 + "\n")


def main():
    print("[RNA] Research Neural Agent — Starting")
    print(f"[RNA] Mode: {'TEST (3 leads)' if TEST_MODE else 'FULL (all leads)'}")
    print("="*60)

    # Load leads
    leads = load_leads(LEADS_CSV, limit=TEST_COUNT if TEST_MODE else None)

    # Run pipeline
    results = run_pipeline(leads, test_mode=TEST_MODE)

    # Save output
    save_output(results, OUTPUT_CSV)

    # Show comparison for first lead
    if results:
        print("\n[RUNNER] Comparando genérica vs personalizada para primeiro lead:")
        compare_generic_vs_personalized(leads[0], results[0]["mensagem_personalizada"])

    print("\n[RNA] [OK] Complete!")
    print(f"[RNA] Results: {OUTPUT_CSV}")


if __name__ == "__main__":
    main()