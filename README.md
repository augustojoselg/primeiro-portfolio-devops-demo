# Primeiro Portfólio DevOps

API Python para praticar testes, Docker e integração contínua. O modelo `ci.yml.example` descreve Ruff, testes e build em pull requests e na branch main.

```bash
python3 -B -m unittest -v
docker compose up --build -d --wait
curl -fsS http://127.0.0.1:8000/healthz
curl -fsS http://127.0.0.1:8000/
curl -fsS http://127.0.0.1:8000/metrics
docker compose down
```

Cada acesso a `/` incrementa `demo_requests_total` no processo. O contador reinicia quando o contêiner é recriado. Use apenas em laboratório local.
