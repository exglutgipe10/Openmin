# Spartano Media Skill

## Status
- **Criada**: 2026-04-13
- **Skill**: `spartano-media`
- **Arquivo**: `~/.hermes/skills/spartano/spartano-media/SKILL.md`

## Capacidade — Imagens
Usa `vision_analyze` (built-in, funciona neste ambiente).

Funciona com:
- URLs de imagem
- Caminhos locais via WSL `/mnt/*`
- Screenshots

## Capacidade — Áudio

### Limitação Atual
O Hermes Agent neste ambiente (WSL/Linux sem GPU) não consegue rodar Whisper localmente.
- CUDA library `libcublas.so.12` não disponível
- Sem pip para instalar dependências

### Solução Híbrida
1. **Áudio curto (<1min)**: tento processar via terminal/ffmpeg
2. **Áudio longo**: delego para **Claude Code no Windows** (que tem GPU)
3. **YouTube**: uso skill `youtube-content`

## Integrações

| Recurso | Status | Como usar |
|---------|--------|-----------|
| `vision_analyze` | ✅ Funciona | Direct tool call |
| Whisper (local) | ❌ Bloqueado | Delegar para Claude Code |
| Claude Code + whisper | ✅ Disponivel | `claude --acp` no Windows |
| youtube-content | ✅ Funciona | Skill dedicada |
| ffmpeg | ⚠️ Testar | Terminal |

## Fluxo

```text
Usuário envia mídia
       │
       ▼
Imagem? → vision_analyze() → vault
       │
       ▼
YouTube? → youtube-content → vault
       │
       ▼
Áudio longo? → delegate → Claude Code (Windows) → vault
       │
       ▼
Voice msg? → reportar limitação
```

## Tags
#mídia #imagem #áudio #skill #spartano
