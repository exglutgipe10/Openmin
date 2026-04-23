# Guia Instalação Local — Secretary V3 Spartana

**Meta:** Rodar tudo localmente antes de migrar para VPS

---

## Stack Local

| Ferramenta | Instalação | Porta |
|------------|------------|-------|
| **N8N** | Docker | localhost:5678 |
| **Chatwoot** | Docker | localhost:3000 |
| **PostgreSQL** | Docker | localhost:5432 |
| **ZAPI** | Emulator/Bridge | localhost:3333 |

---

## 1. Pré-requisitos

```bash
# Verificar Docker
docker --version

# Verificar Docker Compose
docker-compose --version
```

---

## 2. Criar docker-compose.yml

```yaml
version: '3.8'

services:
  # N8N - Automações
  n8n:
    image: n8nio/n8n
    container_name: n8n
    ports:
      - "5678:5678"
    environment:
      - N8N_BASIC_AUTH_ACTIVE=true
      - N8N_HOST=localhost
      - N8N_PORT=5678
      - WEBHOOK_URL=http://localhost:5678
      - TZ=America/Sao_Paulo
    volumes:
      - n8n_data:/home/node/.n8n
    restart: unless-stopped

  # PostgreSQL - Banco de Dados
  postgres:
    image: postgres:17
    container_name: postgres
    ports:
      - "5432:5432"
    environment:
      - POSTGRES_USER=n8n
      - POSTGRES_PASSWORD=n8n123
      - POSTGRES_DB=n8n
    volumes:
      - postgres_data:/var/lib/postgresql/data
    restart: unless-stopped

  # Chatwoot - Atendimento
  chatwoot:
    image: chatwoot/chatwoot:latest
    container_name: chatwoot
    ports:
      - "3000:3000"
    environment:
      - POSTGRES_HOST=postgres
      - POSTGRES_USERNAME=n8n
      - POSTGRES_PASSWORD=n8n123
      - POSTGRES_DATABASE=chatwoot
      - REDIS_URL=redis://redis:6379
      - FRONTEND_URL=http://localhost:3000
      - TZ=America/Sao_Paulo
    volumes:
      - chatwoot_data:/app/storage
    depends_on:
      - postgres
      - redis
    restart: unless-stopped

  # Redis - Cache
  redis:
    image: redis:7-alpine
    container_name: redis
    ports:
      - "6379:6379"
    volumes:
      - redis_data:/data
    restart: unless-stopped

volumes:
  n8n_data:
  postgres_data:
  chatwoot_data:
  redis_data:
```

---

## 3. Comandos

```bash
# Subir todos os serviços
docker-compose up -d

# Ver status
docker-compose ps

# Ver logs N8N
docker-compose logs -f n8n

# Ver logs Chatwoot
docker-compose logs -f chatwoot

# Parar todos
docker-compose down
```

---

## 4. URLs de Acesso

| Serviço | URL | Credenciais |
|---------|-----|-------------|
| N8N | http://localhost:5678 | Criar conta |
| Chatwoot | http://localhost:3000 | admin@chatwoot.com / password123 |

---

## 5. Ordem de Configuração

### Fase 1: Infraestrutura
- [ ] Subir Docker Compose
- [ ] Configurar PostgreSQL
- [ ] Testar N8N
- [ ] Configurar Chatwoot

### Fase 2: Integrações
- [ ] Conectar N8N + PostgreSQL
- [ ] Conectar N8N + Chatwoot
- [ ] Configurar ZAPI (se disponível)

### Fase 3: Workflows
- [ ] Importar workflows do Lucas
- [ ] Importar workflows Spartana
- [ ] Testar fluxo completo

---

## 6. Dica: Para não perder dados

Faça backup periodicamente:
```bash
# Backup PostgreSQL
docker exec postgres pg_dump -U n8n n8n > backup_n8n.sql

# Backup N8N workflows
docker exec n8n tar -czf /tmp/n8n_backup.tar.gz /home/node/.n8n
docker cp n8n:/tmp/n8n_backup.tar.gz ./backup_n8n.tar.gz
```

---

## 7. Limpar Tudo

```bash
# Parar e remover containers
docker-compose down

# Remover volumes (PERDE DADOS!)
docker-compose down -v

# Remover imagens
docker-compose down --rmi all
```

---

## Próximo Passo

1. Criar o docker-compose.yml
2. Subir os serviços
3. Configurar N8N
4. Importar workflows

**Quer que eu crie o arquivo docker-compose.yml completo?**
