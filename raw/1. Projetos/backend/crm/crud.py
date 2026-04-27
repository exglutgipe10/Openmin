"""CRUD operations for Spartana CRM (envios + followups)."""
from datetime import date
from .connection import get_cursor


def insert_envio(telefone, nome, cidade, data_envio, message_id=None):
    """Insert new envio (lead with initial message sent)."""
    with get_cursor() as cur:
        cur.execute(
            """INSERT INTO envios (telefone, nome, cidade, data_envio, message_id)
               VALUES (%s, %s, %s, %s, %s)""",
            (telefone, nome, cidade, data_envio, message_id)
        )


def update_envio_status(telefone, status):
    """Update envio status (SENT -> RESPONDIDO, etc)."""
    with get_cursor() as cur:
        cur.execute(
            "UPDATE envios SET status = %s WHERE telefone = %s",
            (status, telefone)
        )


def insert_followup(envio_id, tipo, status='PENDING'):
    """Insert new followup record."""
    with get_cursor() as cur:
        cur.execute(
            """INSERT INTO followups (envio_id, tipo, status)
               VALUES (%s, %s, %s)""",
            (envio_id, tipo, status)
        )


def mark_followup_sent(id, message_id):
    """Mark followup as sent with timestamp and message_id."""
    with get_cursor() as cur:
        cur.execute(
            """UPDATE followups
               SET status = 'SENT', data_envio = %s, message_id = %s
               WHERE id = %s""",
            (date.today(), message_id, id)
        )


def get_leads_pendentes():
    """Get leads with pending followups."""
    with get_cursor() as cur:
        cur.execute(
            """SELECT e.id, e.telefone, e.nome, e.cidade, f.tipo, f.id as followup_id
               FROM envios e JOIN followups f ON e.id = f.envio_id
               WHERE f.status = 'PENDING'"""
        )
        return cur.fetchall()


def get_funil():
    """Get pipeline funnel view."""
    with get_cursor() as cur:
        cur.execute("SELECT * FROM funil")
        return cur.fetchall()
