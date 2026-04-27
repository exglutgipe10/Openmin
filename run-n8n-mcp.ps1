 @"
  docker run -d --name n8n-mcp -p 5679:5679 -e N8N_HOST=http://localhost:5678 -e N8N_API_KEY
  =eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIyOGI3NzQ5MS00NjBmLTRiNzctYjA3Ny05Njk5ZmM5
  OWI4MDkiLCJpc3MiOiJuOG4iLCJhdWQiOiJwdWJsaWMtYXBpIiwianRpIjoiMTA3ZGI3ODUtODBkMC00YzdhLTgwYW
  UtMDI1MDJiYjNkZjljIiwiaWF0IjoxNzc2OTY0OTU3fQ.YiE59qXB2PpVYUwxLpQ9EpbCdKB404K0VhxDLHjM7ts
  ghcr.io/czlonkowski/n8n-mcp:latest
  "@ | Out-File -FilePath E:\AI\Spartano\Openmind\run-n8n-mcp.ps1 -Encoding utf8