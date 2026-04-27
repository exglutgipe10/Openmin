-- PostgreSQL CRM Schema for Spartana Follow-Up Tracking

-- Table: envios (leads that received initial message)
CREATE TABLE IF NOT EXISTS envios (
  id SERIAL PRIMARY KEY,
  telefone VARCHAR(20) NOT NULL UNIQUE,
  nome VARCHAR(255),
  cidade VARCHAR(100),
  data_envio DATE,
  status VARCHAR(50) DEFAULT 'SENT',
  message_id VARCHAR(100),
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Table: followups (follow-up records per lead per day)
CREATE TABLE IF NOT EXISTS followups (
  id SERIAL PRIMARY KEY,
  envio_id INTEGER REFERENCES envios(id) ON DELETE CASCADE,
  tipo VARCHAR(20) CHECK (tipo IN ('dia_3', 'dia_7', 'dia_14')),
  status VARCHAR(50) DEFAULT 'PENDING',
  data_envio DATE,
  message_id VARCHAR(100),
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Index for faster lookups
CREATE INDEX IF NOT EXISTS idx_followups_envio_id ON followups(envio_id);
CREATE INDEX IF NOT EXISTS idx_followups_status ON followups(status);

-- View: funil (pipeline funnel with stages)
CREATE OR REPLACE VIEW funil AS
SELECT
  e.telefone,
  e.nome,
  e.cidade,
  e.status AS status_envio,
  e.data_envio,
  COALESCE(f.dia_3_sent, FALSE) AS followup_dia3,
  COALESCE(f.dia_7_sent, FALSE) AS followup_dia7,
  COALESCE(f.dia_14_sent, FALSE) AS followup_dia14,
  CASE
    WHEN e.status = 'RESPONDIDO' THEN 'CONVERTIDO'
    WHEN f.dia_14_sent THEN 'SEM_SEGUIMENTO'
    WHEN f.dia_7_sent THEN 'EM_NEGOCIACAO'
    WHEN f.dia_3_sent THEN 'FOLLOW_UP'
    ELSE 'PRIMEIRO_CONTATO'
  END AS etapa
FROM envios e
LEFT JOIN (
  SELECT
    envio_id,
    MAX(CASE WHEN tipo = 'dia_3' AND status = 'SENT' THEN TRUE ELSE FALSE END) AS dia_3_sent,
    MAX(CASE WHEN tipo = 'dia_7' AND status = 'SENT' THEN TRUE ELSE FALSE END) AS dia_7_sent,
    MAX(CASE WHEN tipo = 'dia_14' AND status = 'SENT' THEN TRUE ELSE FALSE END) AS dia_14_sent
  FROM followups
  GROUP BY envio_id
) f ON e.id = f.envio_id;
