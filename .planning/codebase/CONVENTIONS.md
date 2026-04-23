# CONVENTIONS.md — Spartano Brain

**Mapped:** 2026-04-15
**Focus:** Code Style & Patterns

---

## Python Conventions

### Style
- **Formatter:** No explicit formatter configured
- **Linter:** Not specified (ESLint for JS/TS)
- **Style:** snake_case for variables/functions, PascalCase for classes

### Settings Pattern
```python
from pydantic_settings import BaseSettings
from pydantic import Field

class Settings(BaseSettings):
    GEMINI_API_KEY: str = Field(default="", description="...")
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
```

### FastAPI Patterns
```python
from fastapi import APIRouter, HTTPException

router = APIRouter(prefix="/ingest", tags=["ingest"])

@router.post("/file")
async def upload_file(file: UploadFile = File(...)):
    ...
```

### Error Handling
- Use `HTTPException` for API errors
- Return JSON with error details

---

## TypeScript Conventions

### Style
- **Formatter:** ESLint + Prettier (via Next.js)
- **Style:** camelCase for variables, PascalCase for components

### Component Pattern
```typescript
export default function PageName() {
  return <div>...</div>
}
```

### State Management (Zustand)
```typescript
import { create } from 'zustand'

interface AppState {
  key: string
  setKey: (key: string) => void
}

export const useAppStore = create<AppState>((set) => ({
  key: 'default',
  setKey: (key) => set({ key }),
}))
```

---

## API Response Patterns

### Success
```json
{ "status": "ok", "data": {...} }
```

### Error
```json
{ "status": "error", "detail": "message" }
```

### SSE Progress
```
data: {"step": "extracting", "progress": 25}
data: {"step": "cleaning", "progress": 50}
```

---

## Vault Note Frontmatter

```yaml
---
id: unique-note-id
tipo: conceito|projeto|cliente|aprendizado|reuniao|estrategia
titulo: Note Title
criado: 2026-04-15
status: ativo|revisao|arquivado
tags: [tag1, tag2]
fonte: manual|agent|ingestion
agente_criador: orion
links_relacionados: [[note-id]]
embedding_sync: true|false
embedding_version: "1.0"
confianca: 0.8
---
```

---

## Git Conventions

| Type | Format |
|------|--------|
| Feature | `feat: add new endpoint` |
| Bug fix | `fix: resolve issue` |
| Docs | `docs: update readme` |
| Refactor | `refactor: simplify logic` |

---

## Key Patterns

### Job Tracking
- Jobs stored in memory (no persistent queue)
- Status: `pending` → `processing` → `complete` | `failed`
- Progress via SSE stream

### Embedding Pipeline
1. Extract text
2. Clean (remove headers/footers)
3. Chunk (512 tokens, 50 overlap)
4. Embed (Gemini)
5. Upsert (Pinecone)

### Frontmatter Required Fields
- `id`, `tipo`, `titulo`, `criado`, `status`, `tags`
- `fonte`, `agente_criador`, `embedding_sync`, `embedding_version`
- `confianca` (0.0-1.0)
