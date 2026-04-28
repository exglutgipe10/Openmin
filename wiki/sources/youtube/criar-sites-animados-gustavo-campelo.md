---
type: source
title: "Criar Sites Animados Nunca Foi Tão Rápido"
source_file: "raw/Youtube/Criar Sites Animados Nunca Foi Tão Rápido.md"
source_url: "https://www.youtube.com/watch?v=jNIXAjLxv44"
author: "Gustavo Campelo"
date_created: 2026-04-28
date_updated: 2026-04-28
source_count: 0
tags: [youtube, web-development, video-background, optimization, javascript]
status: draft
---

## TL;DR

Gustavo Campelo teaches how to create animated websites with video backgrounds without harming SEO or performance. The technique: use a static image (first video frame) as initial load → lazy-load the video via JavaScript only after the page content loads → compress with Handbrake (9MB → 1.79MB). Tools: Figma for layout, Gemini/AI for image generation, Google Flow for video generation from image frames, Handbrake for compression, and vanilla JS for lazy loading.

## Key Claims

1. **Video backgrounds add visual appeal without hurting optimization**: The trick is that the site renders with normal HTML/CSS. Then JavaScript creates a video element that's lazy-loaded after the window "load" event fires. While the video is loading, the initial image (first video frame) is shown. When the video can fully play, it fades in. With 4G slow simulation in Chrome DevTools, you can see: page delivered in <1 second, then video starts loading.

2. **Image generation**: Use Pinterest for reference → copy image → paste into Gemini → ask for a variation with darker center, darker edges → download. Use WebP exporter plugin in Figma (90% quality, very lightweight).

3. **Video generation**: Use Google Flow (Google Labs) → choose "frames to video" → set first frame and last frame as the same image → generates a smooth looping video (degrade effect). Download, remove watermark via CapCut or Premiere, compress.

4. **Compression with Handbrake**: Open video → click start conversion → from 9MB down to 1.79MB with imperceptible quality loss. This is mandatory for web performance.

5. **The lazy-load JavaScript**: Window addEventListener 'load' → create video element with attributes (autoplay, muted, playsinline, loop) → select the container div → append video as child. Also listens for 'canplay' event on video to fade from opacity: 0 to opacity: 1 when ready.

6. **CSS for the background**: The container is position: absolute, inset: 0, width: 100%, height: 100%. Both image and video are object-fit: cover, object-position: center. The video doesn't block page rendering.

## Key Quote

> "O seu usuário nem vai perceber que aquilo ali ele transicionou de uma imagem para um vídeo, principalmente se a internet dele for boa."

## Entities

- [[Gustavo Campelo]]

## Concepts

- [[web-design|Web Design]]
- [[video-background|Vídeo de Fundo]]
- [[lazy-loading|Lazy Load]]
- [[performance-optimization|Otimização de Performance]]
- [[javascript|JavaScript]]
- [[figma|Figma]]

## Open Questions

- How to handle mobile browsers that block autoplay video?
- How to create accessible video alternatives for slower connections?