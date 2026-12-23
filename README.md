# Primeiro Portfólio DevOps

API Python para praticar testes, Docker e integração contínua. O workflow `.github/workflows/ci.yml` executa Ruff, testes e build em pull requests e na branch main.

```bash
python3 -B -m unittest -v
docker compose up --build -d --wait
curl -fsS http://127.0.0.1:8000/healthz
curl -fsS http://127.0.0.1:8000/
curl -fsS http://127.0.0.1:8000/metrics
docker compose down
```

Cada acesso a `/` incrementa `demo_requests_total` no processo. O contador reinicia quando o contêiner é recriado. Use apenas em laboratório local.

Para testar em um cluster kind chamado portfolio, carregue a imagem do commit e aplique o manifesto em um namespace de laboratório.

```bash
docker build -t portfolio-demo:404-v1 .
kind load docker-image portfolio-demo:404-v1 --name portfolio
kubectl --context kind-portfolio create namespace demo-git
kubectl --context kind-portfolio -n demo-git apply -f deploy/
kubectl --context kind-portfolio -n demo-git rollout status deployment/demo
```

Com Argo CD, use o diretório `deploy` como origem e `demo-git` como destino. A imagem é local. Atualize a tag ao mudar o código.
