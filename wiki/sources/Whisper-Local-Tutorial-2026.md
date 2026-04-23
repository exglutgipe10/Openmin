# Tutorial — Como Rodar Whisper Localmente (offline)

## Fonte
- **URL**: https://www.youtube.com/watch?v=U87ywEWc1_c
- **Título**: Want to convert audio to text completely offline?
- **Assunto**: Instalação do Whisper.cpp localmente (sem API externa)

## Resumo

Tutorial passo a passo para transcrever áudio offline usando Whisper.cpp.

## Pré-requisitos
1. Arquivo de áudio (WAV, MP3, etc.)
2. Whisper.cpp build (CUDA para GPU NVIDIA, CPU para outros)
3. FFmpeg (para converter para 16-bit)
4. Modelo Whisper (recomendado: large 8-bit quantized)

## Passos

### 1. Download do Whisper.cpp
- Ir para: https://github.com/ggerganov/whisper.cpp/releases
- Baixar versão CUDA (com GPU NVIDIA) ou CPU
- Extrair e renomear pasta para `whisper`

### 2. Download do Modelo
- Ir para: https://huggingface.co/ggerganov/whisper.cpp
- Baixar modelo large 8-bit quantized (ggml-large.bin)
- Colocar no diretório do projeto

### 3. Instalar FFmpeg
```bash
winget install ffmpeg
```

### 4. Converter Áudio para 16-bit
```bash
ffmpeg -i meu_audio.wav -acodec pcm_s16le -ar 16000 audio_16bit.wav
```

### 5. Transcrever
```bash
whisper\whisper-cli.exe -m ggml-large.bin -f audio_16bit.wav
```

### Com word-level timestamps
```bash
whisper\whisper-cli.exe -m ggml-large.bin -f audio_16bit.wav --max-len 1
```

## Integração com Python
O tutorial menciona server.exe para expor API:
```bash
whisper\whisper-server.exe
```
Depois consumir via requests (Python) ou fetch (JS).

## Por Que Isso Importa
- **Sem custo de API** — roda 100% offline
- **Whisper.cpp é rápido** — muito mais leve que Whisper original
- **8-bit quantization** — funciona em GPUs com memória limitada

## Tags
#whisper #transcricao #audio #tutorial #offline #llm-tools
