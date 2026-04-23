# CONCERNS.md — Spartano Brain

**Mapped:** 2026-04-15
**Focus:** Technical Debt & Issues

---

## 🔴 Critical Issues

### 1. EvolutionAPI Key Hardcoded
- **Location:** `envios.py`, N8N workflows
- **Issue:** API key `623781956CF5-468A-9AFA-C31DBCF2B073` hardcoded in multiple files
- **Risk:** Credential exposure if repo is public
- **Fix:** Use environment variable `EVOLUTION_API_KEY`

### 2. No Authentication
- **Issue:** FastAPI backend has no auth on any endpoint
- **Risk:** Anyone can access RAG search, upload files
- **Fix:** Add API key middleware or JWT auth

### 3. Job State Not Persistent
- **Issue:** Jobs stored in memory only (`job_manager.py`)
- **Risk:** Jobs lost on server restart
- **Fix:** Redis or SQLite for job persistence

---

## 🟡 Technical Debt

### 1. No TypeScript Types
- Frontend has minimal type definitions
- All API responses use `any` or implicit types

### 2. No Unit Tests
- No pytest, no Jest, no Playwright configured
- Manual testing only

### 3. Whisper Not Integrated
- Transcription planned but not in FastAPI
- Currently requires manual Claude Code invocation

### 4. CORS Wide Open
- `allow_origins=["*"]` in production
- Should restrict to specific origins

### 5. Vault Path via WSL
- Uses `/mnt/e/` path (WSL-only)
- Won't work on native Windows Python

---

## 🟢 Performance Concerns

### 1. Large File Processing
- No chunk size limit enforced
- Large PDFs may cause memory issues

### 2. Pinecone Upsert Rate
- No batch optimization
- Many small upserts instead of bulk

### 3. Frontend Bundle Size
- No lazy loading configured
- All pages loaded initially

---

## 📋 Known Issues

| Issue | Severity | Status |
|-------|----------|--------|
| Hardcoded API keys | 🔴 Critical | Open |
| No auth on API | 🔴 Critical | Open |
| Jobs not persistent | 🟡 Medium | Open |
| No tests | 🟡 Medium | Open |
| CORS too permissive | 🟡 Medium | Open |
| Whisper not integrated | 🟡 Medium | Open |
| WSL-only vault path | 🟡 Medium | Open |

---

## ⚠️ Anti-Patterns in Code

1. **Sync file I/O in async endpoints**
   - Should use `aiofiles` for async file operations

2. **No error boundaries in React**
   - Component errors crash entire page

3. **Direct DOM manipulation**
   - Some components use refs for measurements

4. **Magic numbers**
   - Chunk sizes, delays use literal values

---

## 🚀 Recommended Fixes (Priority Order)

1. Move API keys to `.env` (Critical)
2. Add API key middleware (Critical)
3. Implement job persistence (Medium)
4. Add basic unit tests (Medium)
5. Fix CORS configuration (Medium)
6. Add TypeScript types (Low)
7. Integrate Whisper (Low)
