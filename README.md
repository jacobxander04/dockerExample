# dockerExample

Interview prep - Python Flask application with Docker and Kubernetes deployment

## Quick Start

### Run locally with Docker Compose

```bash
docker-compose up --build
```

Visit `http://localhost:5000` to test the app.

### Build Docker Image

```bash
docker build -t python-app:latest .
```

### Run Docker Container

```bash
docker run -p 5000:5000 python-app:latest
```

## Kubernetes Deployment

### Prerequisites

- Kubernetes cluster running (minikube, Docker Desktop, or cloud provider)
- `kubectl` installed and configured
- Docker image built and available

### Build and Push Image

```bash
docker build -t python-app:latest .
# Tag for your registry (e.g., Docker Hub)
docker tag python-app:latest <your-registry>/python-app:latest
docker push <your-registry>/python-app:latest
```

### Deploy to Kubernetes

```bash
# Apply all manifests
kubectl apply -f k8s/

# Check deployment status
kubectl get deployments
kubectl get pods
kubectl get svc

# View logs
kubectl logs -f deployment/python-app

# Port forward to test locally
kubectl port-forward svc/python-app 8080:80
# Visit http://localhost:8080
```

### Rollout Updates

```bash
# Update image
kubectl set image deployment/python-app python-app=<your-registry>/python-app:v2

# Check rollout status
kubectl rollout status deployment/python-app

# Rollback if needed
kubectl rollout undo deployment/python-app
```

### Cleanup

```bash
kubectl delete -f k8s/
```

## Project Structure

```
.
├── app.py              # Flask application
├── requirements.txt    # Python dependencies
├── Dockerfile          # Docker image configuration
├── docker-compose.yml  # Docker Compose setup
├── .dockerignore       # Files to exclude from Docker build
├── k8s/
│   ├── deployment.yaml # Kubernetes Deployment
│   ├── service.yaml    # Kubernetes Service
│   └── ingress.yaml    # Kubernetes Ingress
└── README.md
```
