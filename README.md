# Wisecow Kubernetes CI/CD

A containerized deployment of the Wisecow application using Docker and Kubernetes, with automated CI/CD through GitHub Actions. This project also includes Python scripts for system health monitoring and application availability checking.

## Project Overview

This project demonstrates:

- Dockerizing the Wisecow application.
- Deploying the application on Kubernetes.
- Exposing the application using Kubernetes Service and Ingress.
- Configuring HTTPS using TLS certificates.
- Automating Docker image builds and deployments using GitHub Actions.
- Monitoring system resources and application availability using Python.

## Technology Stack

| Category | Technologies |
|---|---|
| Application | Bash, Cowsay, Fortune |
| Containerization | Docker |
| Orchestration | Kubernetes, Kind |
| Ingress | Traefik |
| CI/CD | GitHub Actions |
| Container Registry | Docker Hub |
| Scripting | Python |
| Python Libraries | psutil, requests |
| Security | TLS/HTTPS |

## Project Structure

```text
wisecow-kubernetes-cicd/
│
├── .github/
│   └── workflows/
│       └── ci-cd.yaml
│
├── k8s/
│   ├── deployment.yaml
│   ├── service.yaml
│   └── ingress.yaml
│
├── scripts/
│   ├── system_monitor.py
│   └── app_health_checker.py
│
├── helm/
│   └── traefik-values.yaml
│
├── Dockerfile
├── .dockerignore
├── .gitignore
├── requirements.txt
├── kind-config.yaml
├── wisecow.sh
└── README.md
```

## Problem 1: Wisecow Kubernetes Deployment

### 1. Dockerization

The Wisecow application was containerized using a custom Dockerfile.

The container includes:
- Bash
- Cowsay
- Fortune
- Socat

Build the Docker image:

```bash
docker build -t wisecow:v2 .
```

Run the container locally:

```bash
docker run -d --name wisecow -p 4499:4499 wisecow:v2
```

Test the application:

```bash
curl http://localhost:4499
```

### 2. Kubernetes Deployment

A Kind Kubernetes cluster was created for local deployment.

Create the cluster:

```bash
kind create cluster --config kind-config.yaml
```

Load the local image:

```bash
kind load docker-image wisecow:v2 --name accuknox
```

Apply Kubernetes manifests:

```bash
kubectl apply -f k8s/
```

The deployment uses two replicas to maintain application availability.

Verify the deployment:

```bash
kubectl get deployments
kubectl get pods
kubectl get services
```

### 3. Ingress and TLS Configuration

Traefik was installed as the Kubernetes Ingress Controller.

A Kubernetes TLS secret was created using a self-signed certificate.

The Ingress configuration routes requests for `wisecow.local` to the Wisecow service over HTTPS.

Add the following entry to `/etc/hosts`:

```text
127.0.0.1 wisecow.local
```

Test HTTPS:

```bash
curl -k https://wisecow.local
```

**Note:** The self-signed certificate is intended for local testing. Browsers will display a certificate warning unless the certificate is trusted.

### 4. Docker Hub Integration

The application image is published to Docker Hub.

**Docker Hub Repository:**  
https://hub.docker.com/r/koushiksiripuram/wisecow

Image:

```text
koushiksiripuram/wisecow:latest
```

### 5. CI/CD Pipeline

GitHub Actions automates the application build and deployment process.

The workflow is triggered whenever changes are pushed to the `main` branch.

Pipeline stages:

1. Checkout the source code.
2. Authenticate with Docker Hub.
3. Build the Docker image.
4. Push the image to Docker Hub.
5. Update the Kubernetes deployment.
6. Verify deployment rollout status.

A self-hosted GitHub Actions runner is used because the Kind cluster runs locally.

Required GitHub repository secrets:

| Secret | Description |
|---|---|
| `DOCKER_USERNAME` | Docker Hub username |
| `DOCKER_TOKEN` | Docker Hub access token |

The deployment is updated using:

```bash
kubectl set image deployment/wisecow \
  wisecow=koushiksiripuram/wisecow:latest

kubectl rollout status deployment/wisecow
```

## Problem 2: Python Automation Scripts

Two Python scripts were developed to automate basic system and application health checks.

### 1. System Health Monitoring

File: `scripts/system_monitor.py`

This script monitors important system resource metrics:

- CPU utilization
- Memory utilization
- Disk utilization

It generates a health report and displays warning messages when resource usage exceeds 80%.

Run:

```bash
python3 scripts/system_monitor.py
```

Dependency:

```text
psutil
```

### 2. Application Health Checker

File: `scripts/app_health_checker.py`

This script checks the availability of configured web applications.

Features:

- Sends HTTP GET requests to configured URLs.
- Checks HTTP response status codes.
- Displays UP or DOWN status.
- Handles connection errors and request timeouts.

Run:

```bash
python3 scripts/app_health_checker.py
```

Dependency:

```text
requests
```

## Installation and Execution

Clone the repository:

```bash
git clone https://github.com/koushiksiripuram/wisecow-kubernetes-cicd.git

cd wisecow-kubernetes-cicd
```

Install Python dependencies using a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate

pip install -r requirements.txt
```

Run the monitoring scripts:

```bash
python3 scripts/system_monitor.py
python3 scripts/app_health_checker.py
```

## Verification

The following checks were performed:

- Successfully built and ran the Docker image.
- Verified the Wisecow HTTP response.
- Successfully deployed two application replicas on Kubernetes.
- Verified service connectivity.
- Configured Traefik Ingress and TLS.
- Verified HTTPS response with HTTP 200.
- Successfully published the Docker image to Docker Hub.
- Verified automated GitHub Actions build and deployment.
- Tested both Python scripts successfully.

## Author

**Koushik Siripuram**

GitHub: https://github.com/koushiksiripuram

Docker Hub: https://hub.docker.com/u/koushiksiripuram
