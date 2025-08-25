# 🚀 DevOps QR Code Generator

A **DevOps-capstone project** that deploys a full-stack QR Code Generator application on **AWS EKS**, automated with **GitLab CI/CD**, containerized with **Docker**, and monitored using **Prometheus + Grafana**.

---

## 📖 Table of Contents
- [Project Overview](#project-overview)
- [Architecture](#architecture)
- [CI/CD Pipeline](#cicd-pipeline)
- [Kubernetes Deployment](#kubernetes-deployment)
- [Application Demo](#application-demo)
- [Monitoring](#monitoring)
- [Tech Stack](#tech-stack)
- [How to Run](#how-to-run)
- [Acknowledgements](#acknowledgements)

---

## 📝 Project Overview
This project demonstrates a **DevOps workflow** for taking a sample web application (QR code generator) and:
1. **Containerizing** the API and Frontend into Docker images
2. **Automating builds & deployments** with GitLab CI/CD
3. **Deploying to Amazon EKS** using Kubernetes manifests
4. **Storing QR codes in AWS S3**
5. **Monitoring the cluster** with Prometheus & Grafana

---

**Flow**:
- User → Frontend (Next.js) → API (FastAPI) → S3 bucket (QR code storage)
- CI/CD builds Docker images → pushes to Docker Hub → deploys to EKS
- Prometheus scrapes metrics → Grafana visualizes dashboards

---

## 🔄 CI/CD Pipeline
The GitLab pipeline automates:
- `build & push` of both API and Frontend images
- `manual deploy` step that applies Kubernetes manifests to EKS

![GitLab Pipeline Success](./screenshots/gitlab_pipeline_success.png)

> Pipeline definition is in [`.gitlab-ci.yml`](./.gitlab-ci.yml).  
> Pipelines run on **GitLab**; if you’re viewing this on GitHub, see the GitLab link below.
![GitLab Repo](https://gitlab.com/zeynalabdin.hamidov/devops-qr-code-project.git)

---

## ☸️ Kubernetes Deployment
Workloads deployed to **Amazon EKS**.

```bash
kubectl get pods
kubectl get svc
```
![EKS Cluster](./screenshots/eks_cluster.png)
![Kubernetes Pods](./screenshots/k8s_pods.png)
![Kubernetes Services](./screenshots/k8s_services.png)

## 🌐 Application Demo
Frontend served via AWS LoadBalancer Service.
1. Enter a URL
2. Get a QR code hosted on S3
![Application Test](./screenshots/app_test.png)
![S3 Bucket with QR Codes](./screenshots/s3_qr_codes.png)

## 📊 Monitoring
Cluster-level metrics collected by Prometheus and visualized in Grafana.

![Monitoring Pods](./screenshots/monitoring_pods.png)
![Grafan Dashboard](./screenshots/grafana_dashboard.png)

## 🛠️ Tech Stack

1. CI/CD → GitLab
2. Containers → Docker
3. Cloud → AWS EKS + S3
4. Monitoring → Prometheus + Grafana
5. Backend → FastAPI (Python)
6. Frontend → Next.js (Node.js)

## ▶️ How to Run

1. Fork/clone this repo
2. Run "terraform apply" inside infrastructure folder to deploy EKS
3. Set GitLab CI/CD variables:
    DOCKER_HUB_TOKEN, DOCKER_USERNAME
    AWS_ACCESS_KEY_ID, AWS_SECRET_ACCESS_KEY, AWS_DEFAULT_REGION
4. Push changes → GitLab builds & pushes Docker images
5. Manually trigger the Deploy job → applies manifests to EKS

## 🙏 Acknowledgements
This project was inspired by [Original Repo](https://github.com/rishabkumar7/devops-qr-code.git)
The base source code was adapted from Rishab Kumar's work, with modifications in:
1. Dockerization & manifests
2. CI/CD pipeline setup
3. Monitoring integration (Prometheus + Grafana)