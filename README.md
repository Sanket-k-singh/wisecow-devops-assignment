# Wisecow App Deployment

## About
This project is about deploying the Wisecow application using Docker and Kubernetes. HTTPS is configured using NGINX Ingress and a TLS certificate.

## Tools Used
- Docker
- Kubernetes
- Minikube
- kubectl
- NGINX Ingress
- GitHub Actions

## Files
- `Dockerfile` – Builds the application image.
- `wisecow.sh` – Application script.
- `deployment.yaml` – Kubernetes Deployment.
- `service.yaml` – Kubernetes Service.
- `ingress.yaml` – Ingress configuration for HTTPS.
- `.github/workflows/docker-build.yml` – GitHub Actions workflow.

## Setup

Start Minikube:

```bash
minikube start --driver=docker
```

Build the Docker image:

```bash
docker build -t wisecow:latest .
```

Load the image into Minikube:

```bash
minikube image load wisecow:latest
```

Deploy the application:

```bash
kubectl apply -f deployment.yaml
kubectl apply -f service.yaml
```

Check the resources:

```bash
kubectl get pods
kubectl get services
```

## HTTPS Setup

Enable the Ingress controller:

```bash
minikube addons enable ingress
```

Create a TLS Secret using your certificate and key:

```bash
kubectl create secret tls wisecow-tls --cert=wisecow.pem --key=wisecow.key
```

Apply the Ingress configuration:

```bash
kubectl apply -f ingress.yaml
```

Check Ingress:

```bash
kubectl get ingress
```

For local testing, start:

```bash
minikube tunnel
```

Then test HTTPS:

```bash
curl.exe -k --resolve wisecow.local:443:127.0.0.1 https://wisecow.local
```

Note: A self-signed certificate is used for local testing.

## GitHub Actions

GitHub Actions is configured to build the Docker image whenever changes are pushed to the main branch.

## Repository

https://github.com/Sanket-k-singh/wisecow-devops-assignment