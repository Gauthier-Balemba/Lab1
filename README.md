# Hugging Face Pretrained Model Service (Dockerized)

This project serves a **pretrained Hugging Face** sentiment model over a REST API.

- Model: `distilbert-base-uncased-finetuned-sst-2-english`
- Framework: Flask (API) + Waitress (production WSGI server)
- Endpoint: `POST /predict`

## 1) Run locally (without Docker)

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
source .venv/bin/activate

pip install -r requirements.txt
python app.py
```

Test:

```bash
curl -s -X POST http://localhost:5000/predict \
  -H "Content-Type: application/json" \
  -d "{\"text\": \"I love this course!\"}" | python -m json.tool
```

Health check:

```bash
curl -s http://localhost:5000/health | python -m json.tool
```

## 2) Build & run with Docker

Build:

```bash
docker build -t hf-sentiment-service:latest .
```

Run:

```bash
docker run --rm -p 5000:5000 hf-sentiment-service:latest
```

Test (same curl as above).

## 3) Optional: Docker Compose

Edit `docker-compose.yml` and replace `Gbalemba` with your Docker Hub username.

```bash
docker compose up --build
```

## 4) Push to Docker Hub

Login:

```bash
docker login
```

Tag the image:

```bash
docker tag hf-sentiment-service:latest Gbalemba/hf-sentiment-service:latest
```

Push:

```bash
docker push Gbalemba/hf-sentiment-service:latest
```

Your Docker Hub link will look like:
`https://hub.docker.com/r/Gbalemba/hf-sentiment-service`

## 5) What screenshots to include (required by lab)

1. Terminal showing container running:
   - `docker run -p 5000:5000 ...`
2. Terminal showing a request + JSON response:
   - `curl -X POST http://localhost:5000/predict ...`
3. Docker Hub repository page showing your pushed image and tag `latest`.
