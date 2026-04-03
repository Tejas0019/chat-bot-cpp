# 🚀 DEPLOYMENT GUIDE

## Quick Start (Windows Local)

### Step 1: Build
```bash
build.bat
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Run
```bash
startup.bat
```

---

## 🐳 Docker Deployment

### Prerequisites
- Docker installed ([Download](https://www.docker.com/products/docker-desktop))

### Quick Deploy

```bash
# Build image
docker build -t rag-assistant .

# Run container
docker run -p 5000:5000 rag-assistant
```

### With Docker Compose

```bash
docker-compose up -d
```

---

## ☁️ Cloud Deployment Options

### Azure App Service

```bash
# Login
az login

# Create resource group
az group create --name ragapp-rg --location eastus

# Create app service plan
az appservice plan create \
  --name ragapp-plan \
  --resource-group ragapp-rg \
  --sku B2 \
  --is-linux

# Deploy
az webapp up \
  --name ragapp \
  --resource-group ragapp-rg \
  --plan ragapp-plan \
  --runtime "PYTHON:3.10"
```

### AWS Lambda (Serverless)

```bash
# Install SAM CLI
pip install aws-sam-cli

# Create SAM template
sam init

# Deploy
sam deploy --guided
```

### Google Cloud Run

```bash
# Authenticate
gcloud auth login

# Deploy
gcloud run deploy rag-assistant \
  --source . \
  --platform managed \
  --region us-central1
```

---

## 📊 Performance Tuning

### Production Settings (app.py)

```python
# Use Gunicorn instead of Flask dev server
app.run(debug=False)  # Set to False in production

# Important configurations
class ProductionConfig:
    DEBUG = False
    TESTING = False
    PROPAGATE_EXCEPTIONS = True
    WORKERS = 4  # CPU cores
    WORKER_CLASS = 'sync'
    TIMEOUT = 30
```

### Nginx Reverse Proxy (nginx.conf)

```nginx
upstream rag_api {
    server rag-api:5000;
}

server {
    listen 80;
    server_name example.com;

    client_max_body_size 50M;

    location / {
        proxy_pass http://rag_api;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_read_timeout 30s;
    }

    location /static/ {
        alias /app/static/;
        expires 1d;
    }
}
```

---

## 🔐 Security Checklist

- [ ] Disable Flask debug mode
- [ ] Use HTTPS/SSL certificates
- [ ] Set strong file upload limits
- [ ] Configure CORS appropriately
- [ ] Add rate limiting
- [ ] Setup authentication
- [ ] Enable logging
- [ ] Regular backups
- [ ] Monitor error logs
- [ ] Setup alerts

---

## 📈 Monitoring

### Prometheus Metrics

Add to app.py:
```python
from prometheus_client import Counter, Histogram
import time

query_counter = Counter('rag_queries_total', 'Total queries processed')
query_duration = Histogram('rag_query_duration_seconds', 'Query processing time')

@app.route('/query', methods=['POST'])
def query_endpoint():
    query_counter.inc()
    with query_duration.time():
        # ... existing code
```

### ELK Stack (Elasticsearch, Logstash, Kibana)

Configure logging to ship logs to ELK for centralized monitoring.

---

## 🔄 CI/CD Pipeline (GitHub Actions)

Create `.github/workflows/deploy.yml`:

```yaml
name: Deploy to Azure

on:
  push:
    branches: [main]

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      
      - name: Build
        run: docker build -t rag-assistant .
      
      - name: Push to Registry
        run: |
          docker tag rag-assistant:latest ${{ secrets.REGISTRY_URL }}/rag-assistant:latest
          docker push ${{ secrets.REGISTRY_URL }}/rag-assistant:latest
      
      - name: Deploy to Azure
        run: |
          az webapp deployment container config \
            --name ${{ secrets.WEBAPP_NAME }} \
            --resource-group ${{ secrets.RESOURCE_GROUP }} \
            --docker-custom-image-name ${{ secrets.REGISTRY_URL }}/rag-assistant:latest
```

---

## 🧪 Load Testing

```bash
# Install Apache Bench
# On Windows: choco install apache-bench

# Test with 1000 requests, 10 concurrent
ab -n 1000 -c 10 http://localhost:5000/health

# Using wrk
wrk -t4 -c100 -d30s --script=post.lua http://localhost:5000/query
```

---

## 📊 Scaling Strategies

### Horizontal Scaling (Multiple Instances)
- Deploy multiple containers behind load balancer
- Use managed container services (Azure Container Instances, AWS ECS)

### Vertical Scaling (Increase Resources)
- Larger VM/instance size
- More CPU cores
- Increased memory

### Database Optimization
- Add caching layer (Redis)
- Use vector database (Weaviate, Pinecone)
- Index optimization

---

## 🆘 Troubleshooting Deployment

### Container won't start
```bash
docker logs <container-id>
```

### Port already in use
```bash
# Windows
netstat -ano | findstr :5000

# Linux
lsof -i :5000
```

### Memory issues
```bash
docker run -m 2g rag-assistant
```

### Slow queries
- Check logs
- Profile with cProfile
- Optimize embedding dimension
- Add caching

---

Generated: April 2, 2026
