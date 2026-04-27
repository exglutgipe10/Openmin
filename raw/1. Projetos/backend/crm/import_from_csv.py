"""Import data from CSV files into PostgreSQL CRM."""
import csv
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from crm.crud import insert_envio, insert_followup
from crm.connection import get_cursor

CSV_LEADS = 'E:/AI/Spartano/leads_envio.csv'
CSV_FOLLOWUP = 'E:/AI/Spartano/Openmind/backend/data/followup_status.csv'


def import_leads():
    """Import leads from leads_envio.csv into envios table."""
    count = 0
    with open(CSV_LEADS, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            nome = row['nome']
            telefone = row['telefone']
            cidade = row['cidade']
            try:
                insert_envio(telefone, nome, cidade, None, None)
                count += 1
            except Exception as e:
                print(f"Skip {telefone}: {e}")
    print(f"Imported {count} leads")
    return count


def import_followups():
    """Import followup status from followup_status.csv into followups table."""
    count = 0
    with open(CSV_FOLLOWUP, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            telefone = row['telefone']
            with get_cursor() as cur:
                cur.execute(
                    "SELECT id FROM envios WHERE telefone = %s",
                    (telefone,)
                )
                result = cur.fetchone()
                if not result:
                    print(f"Lead not found: {telefone}")
                    continue
                envio_id = result[0]

                for day in ['dia_3', 'dia_7', 'dia_14']:
                    data_envio = row.get(f'data_{day}')
                    status = 'SENT' if data_envio else 'PENDING'
                    insert_followup(envio_id, day, status)
                    count += 1
    print(f"Imported {count} followups")
    return count


if __name__ == "__main__":
    print("Importing leads...")
    import_leads()
    print("Importing followups...")
    import_followups()
    print("Done!")
