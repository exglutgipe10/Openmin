# TESTING.md — Spartano Brain

**Mapped:** 2026-04-15
**Focus:** Testing Practices

---

## Current State

⚠️ **No formal testing framework configured**

Backend and frontend do not have:
- Unit tests
- Integration tests
- E2E tests

---

## Testing Infrastructure

### Backend (Python)
| Component | Status | Alternative |
|-----------|--------|-------------|
| pytest | Not installed | Manual API testing |
| pytest-asyncio | Not installed | - |
| httpx | Available | For manual async testing |

### Frontend (TypeScript)
| Component | Status | Alternative |
|-----------|--------|-------------|
| Jest | Via Next.js | Manual testing |
| Playwright | Not configured | Manual E2E |
| Cypress | Not configured | - |

---

## Manual Testing Workflow

### Backend API
```bash
# Start server
cd backend && uvicorn main:app --reload --port 8000

# Test health
curl http://localhost:8000/health

# Test upload
curl -X POST http://localhost:8000/ingest/file \
  -F "file=@document.pdf"
```

### Frontend
```bash
cd evy-dashboard && npm run dev
# Open http://localhost:3000
```

---

## What Should Be Tested

### Backend
- [ ] File upload → job creation
- [ ] Job status retrieval
- [ ] SSE progress streaming
- [ ] Text extraction accuracy
- [ ] Embedding generation
- [ ] Pinecone upsert

### Frontend
- [ ] Upload drag-drop
- [ ] Progress display
- [ ] Vault tree navigation
- [ ] RAG search results

---

## Recommended Testing Setup

### Backend
```bash
pip install pytest pytest-asyncio httpx
```

### Frontend
```bash
npm install -D @playwright/test
npx playwright install chromium
```

---

## Test Structure (Recommended)

```
backend/
├── tests/
│   ├── unit/
│   │   ├── test_extractor.py
│   │   └── test_gemini.py
│   └── integration/
│       └── test_ingest.py
```

```
evy-dashboard/
├── tests/
│   ├── unit/
│   └── e2e/
│       └── upload.spec.ts
```

---

## Coverage Goals (Recommended)

| Layer | Target |
|-------|--------|
| Core services (gemini, pinecone) | 80%+ |
| API endpoints | 70%+ |
| Frontend components | 60%+ |
