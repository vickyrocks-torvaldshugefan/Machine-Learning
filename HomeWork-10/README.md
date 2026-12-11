<div align="center">
  <img src="https://raw.githubusercontent.com/kubernetes/kubernetes/master/logo/logo.png" alt="Kubernetes Logo" width="100" />
  
  <h1>☸️ Homework 10 — Kubernetes & Model Serving</h1>

  <p>
    <img src="https://img.shields.io/badge/ML%20Zoomcamp-2026-blue?style=for-the-badge&logo=googleclassroom&logoColor=white" alt="ML Zoomcamp" />
    <img src="https://img.shields.io/badge/Kubernetes-Deployment-326CE5?style=for-the-badge&logo=kubernetes&logoColor=white" alt="Kubernetes" />
    <img src="https://img.shields.io/badge/Docker-Containerization-2496ED?style=for-the-badge&logo=docker&logoColor=white" alt="Docker" />
    <img src="https://img.shields.io/badge/Python-3.11-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.11" />
    <img src="https://img.shields.io/badge/FastAPI-Model%20Serving-009688?style=for-the-badge&logo=fastapi&logoColor=white" alt="FastAPI" />
  </p>

  <p>
    <b>From a Machine Learning API to a Kubernetes-powered deployment 🚀</b>
  </p>
</div>

---

## 🎯 Project Overview

This repository contains the solution and documentation for **Machine Learning Zoomcamp 2026 — Module 10: Kubernetes**. 

The objective of this project is to deploy a machine learning prediction API inside a local Kubernetes cluster using **Docker** and **kind** (*Kubernetes in Docker*). Building upon the lead-scoring model from **Homework 5**—which predicts the probability of a lead converting into a customer—we transition from running a standalone container to orchestrating a scalable, resilient Kubernetes service.

### 🧠 What I Practiced
* 🐳 **Containerization:** Building production-ready Docker images for ML applications.
* ☸️ **Cluster Provisioning:** Spinning up local Kubernetes clusters using `kind`.
* 📦 **Image Management:** Loading locally built Docker images directly into Kubernetes nodes.
* 🚀 **Workload Orchestration:** Deploying ML APIs using Kubernetes `Deployments`.
* 🌐 **Service Networking:** Exposing internal applications using Kubernetes `Services` (`ClusterIP`).
* 🔀 **Local Tunneling:** Accessing internal cluster services via `kubectl port-forward`.
* 📈 **Auto-Scaling:** Configuring Horizontal Pod Autoscaling (`HPA`) rules.
* 🧹 **Resource Hygiene:** Cleaning up cluster resources and reclaiming Docker build cache.

---

## 🏗️ Deployment Architecture

The following diagram illustrates how requests flow from the client test script through Kubernetes networking to the containerized FastAPI prediction service, alongside image loading and autoscaling mechanisms:

```mermaid
flowchart TD
    A["👨‍💻 Client / Python Test<br/>(q6_test.py)"] -->|HTTP POST :9696| B["🌐 kubectl Port Forward<br/>(9696:80)"]
    B --> C["🔌 Kubernetes Service<br/>(ClusterIP :80)"]
    C --> D["🚀 Kubernetes Deployment<br/>(subscription)"]
    D --> E["📦 Pod<br/>(subscription-7c9c5d48f4-k6mf2)"]
    E --> F["🐳 Docker Container"]
    F --> G["🧠 ML Prediction API<br/>(FastAPI :9696)"]
    G --> H["📊 Conversion Probability<br/>(0.770)"]

    I["📈 Horizontal Pod Autoscaler<br/>(Min: 1 | Max: 3 | Target CPU: 20%)"] -.->|Monitors & Scales| D

    J["🐳 Local Docker Image<br/>(zoomcamp-model:2026-hw10)"] -->|kind load| K["☸️ kind Cluster<br/>(mlzoomcamp-2026)"]
    K -.->|Provides Image| E

    style A fill:#1e293b,stroke:#38bdf8,stroke-width:2px,color:#fff
    style C fill:#1e3a8a,stroke:#60a5fa,stroke-width:2px,color:#fff
    style D fill:#1e3a8a,stroke:#60a5fa,stroke-width:2px,color:#fff
    style G fill:#065f46,stroke:#34d399,stroke-width:2px,color:#fff
    style I fill:#78350f,stroke:#fbbf24,stroke-width:2px,color:#fff
```

### 🔄 How It Works
1. **Build:** Package the ML application and serialized model (`pipeline.bin`) into a Docker image.
2. **Provision:** Create an isolated local Kubernetes cluster using `kind`.
3. **Load:** Sideload the local Docker image into the `kind` control-plane node.
4. **Deploy:** Apply a `Deployment` manifest to schedule and manage the application `Pod`.
5. **Expose:** Apply a `ClusterIP` `Service` to provide a stable internal network endpoint.
6. **Connect:** Forward a local host port (`9696`) to the Kubernetes Service port (`80`).
7. **Scale:** Attach a `HorizontalPodAutoscaler` (`HPA`) to define replica scaling thresholds.

---

## 🛠️ Technology Stack

| Icon | Technology | Purpose |
| :---: | :--- | :--- |
| 🐍 | **Python 3.11** | Core application and model runtime |
| 🚀 | **FastAPI** | High-performance REST API for model inference |
| ⚡ | **uv** | Fast Python package and dependency management |
| 🐳 | **Docker** | Application containerization and image packaging |
| ☸️ | **Kubernetes** | Container orchestration, self-healing, and scaling |
| 🧩 | **kind** | Running local Kubernetes clusters using Docker containers as nodes |
| ⌨️ | **kubectl** | Command-line interface for interacting with the Kubernetes API |
| 📈 | **HPA (`autoscaling/v2`)** | Horizontal Pod Autoscaling based on resource utilization |

---

## 📂 Project Structure

```text
HomeWork-10/
│
├── README.md          # Complete deployment guide, architecture, and homework answers
└── q6_test.py         # Client test script to query the prediction endpoint
```

> **Note:** The source model artifacts and Kubernetes manifests are sourced from the official ML Zoomcamp repository structure:
> ```text
> machine-learning-zoomcamp-main/
> └── cohorts/2026/homework/
>     ├── 05-deployment/
>     │   ├── Dockerfile
>     │   ├── model.py
>     │   ├── predict.py
>     │   ├── pipeline.bin
>     │   └── q6_test.py
>     └── 10-kubernetes/
>         ├── deployment.yaml
>         ├── service.yaml
>         ├── hpa.yaml
>         ├── homework.md
>         └── homework.yaml
> ```

---

## 🚀 Implementation Workflow

### 1️⃣ Build & Test the Docker Image Locally
Navigate to the Homework 5 deployment directory and build the container image containing the FastAPI app, dependencies, and `pipeline.bin`:

```bash
docker build -t zoomcamp-model:2026-hw10 .
```

Run the container locally to establish a baseline prediction:

```bash
docker run --rm -p 9696:9696 zoomcamp-model:2026-hw10
```

Send a test request using `q6_test.py`:

```bash
python q6_test.py http://localhost:9696/predict
```

**Output:**
```json
{
  "conversion_probability": 0.769799,
  "conversion": true
}
```

<details>
<summary>📌 <b>Question 1 — Conversion Probability</b> (Click to expand)</summary>
<br/>
Rounded to three decimal places: <b><code>0.770</code></b>
</details>

---

### 2️⃣ Verify Local Tooling (`kind` & `kubectl`)
Verify that `kind` and `kubectl` are properly installed and accessible in the system PATH:

```bash
kind version
# Output: kind v0.33.0 go1.26.7 windows/amd64

kubectl version --client
```

---

### 3️⃣ Create a Local Kubernetes Cluster
Spin up a dedicated cluster named `mlzoomcamp-2026`:

```bash
kind create cluster --name mlzoomcamp-2026
```

Verify that the Kubernetes control plane is active and reachable:

```bash
kubectl cluster-info --context kind-mlzoomcamp-2026
```

---

### 4️⃣ Load the Docker Image into `kind`
Because `kind` nodes run in isolated containers, they do not automatically share the host's local Docker daemon image cache. Sideload the image directly into the cluster:

```bash
kind load docker-image zoomcamp-model:2026-hw10 --name mlzoomcamp-2026
```

Confirm the image is registered inside the node's container runtime (`containerd`):

```bash
docker exec mlzoomcamp-2026-control-plane crictl images
```

---

### 5️⃣ Deploy the ML Application
Apply the Kubernetes `Deployment` manifest and monitor the rollout until the Pod reaches a `Running` state:

```bash
kubectl apply -f deployment.yaml --context kind-mlzoomcamp-2026
kubectl rollout status deployment/subscription --context kind-mlzoomcamp-2026
kubectl get pods --context kind-mlzoomcamp-2026
```

**Output:**
```text
NAME                            READY   STATUS    RESTARTS   AGE
subscription-7c9c5d48f4-k6mf2   1/1     Running   0          25s
```

---

### 6️⃣ Expose the Application Using a Service
Apply the `Service` manifest to route internal cluster traffic on port `80` to container port `9696`:

```bash
kubectl apply -f service.yaml --context kind-mlzoomcamp-2026
kubectl get service subscription --context kind-mlzoomcamp-2026
```

**Output:**
```text
NAME           TYPE        CLUSTER-IP     EXTERNAL-IP   PORT(S)   AGE
subscription   ClusterIP   10.96.22.90    <none>        80/TCP    12s
```

---

### 7️⃣ Test Through Kubernetes Port Forwarding
Create a secure tunnel from local port `9696` to port `80` on the `subscription` Service:

```bash
kubectl port-forward service/subscription 9696:80 --context kind-mlzoomcamp-2026
```

In a second terminal window, execute the test script against the forwarded endpoint:

```bash
python q6_test.py
```

✅ **Verification:** The returned conversion probability matched the standalone Docker container baseline (`0.770`) well within the homework tolerance of `0.005`.

---

### 8️⃣ Configure Horizontal Pod Autoscaling (HPA)
Apply the `autoscaling/v2` HPA manifest to automatically scale Pod replicas based on CPU demand:

```bash
kubectl apply -f hpa.yaml --context kind-mlzoomcamp-2026
kubectl get hpa subscription-hpa --context kind-mlzoomcamp-2026
```

| Parameter | Configured Value |
| :--- | :--- |
| **Target Deployment** | `subscription` |
| **Minimum Replicas** | `1` |
| **Maximum Replicas** | `3` |
| **CPU Utilization Target** | `20%` |

> **💡 Note on Metrics Server:** In a fresh `kind` cluster, the CPU target initially displays `<unknown>/20%` because `metrics-server` is not installed by default. While the HPA resource is valid and active, deploying `metrics-server` is required in production for the controller to read live Pod CPU telemetry and trigger scaling events.

---

## 📝 Homework Answers Summary

| Question | Topic / Description | Answer |
| :---: | :--- | :--- |
| **Q1** | Lead conversion probability | `0.770` |
| **Q2** | Local environment versions (`kind` / `kubectl`) | *Recorded* |
| **Q3** | Smallest deployable Kubernetes computing unit | `Pod` |
| **Q4** | Default Kubernetes Service type | `ClusterIP` |
| **Q5** | Command to sideload a local Docker image into `kind` | `kind load docker-image` |
| **Q6** | Target container port exposed by the FastAPI app | `9696` |
| **Q7** | Service label selector matching the Deployment Pods | `app: subscription` |
| **Q8** | HPA maximum replica count | `3` |

---

## 🧹 Cleanup & Resource Management

After validating all endpoints and configurations, tear down the local cluster and prune unused Docker build artifacts to free disk space:

```bash
# 1. Delete the kind cluster
kind delete cluster --name mlzoomcamp-2026
kind get clusters

# 2. Remove the homework Docker image
docker rmi zoomcamp-model:2026-hw10

# 3. Prune dangling Docker build cache (~2.2 GB reclaimed)
docker builder prune -f
docker system df
```

---

## 🎓 Key Learnings & Takeaways

| Concept | Key Takeaway |
| :--- | :--- |
| **Docker Image** | Packages the ML model, inference code, and Python runtime into an immutable artifact. |
| **kind** | Enables rapid local Kubernetes testing by running cluster nodes as Docker containers. |
| **Pod** | The smallest scheduling unit in Kubernetes, encapsulating one or more tightly coupled containers. |
| **Deployment** | Declaratively manages Pod lifecycles, rolling updates, and desired replica counts. |
| **Service (`ClusterIP`)** | Abstracts ephemeral Pod IPs behind a stable internal DNS name and virtual IP. |
| **Port Forwarding** | Bridges local developer machines to private cluster services without exposing public ingress. |
| **HPA** | Dynamically adjusts replica counts to handle traffic spikes while optimizing resource usage. |

> ### 💡 Biggest Takeaway
> **Docker** solves how an ML application is *packaged*, while **Kubernetes** solves how that application is *orchestrated, networked, and scaled* in production.

---

## 📚 References & Resources

* ☸️ [Kubernetes Official Documentation](https://kubernetes.io/docs/home/)
* 🧩 [kind (Kubernetes in Docker) Documentation](https://kind.sigs.k8s.io/)
* 🐳 [Docker Documentation](https://docs.docker.com/)
* ⌨️ [kubectl Cheat Sheet](https://kubernetes.io/docs/reference/kubectl/cheatsheet/)

---

<div align="center">
  <img src="https://img.shields.io/badge/Status-Completed-success?style=flat-square" alt="Status Completed" />
  <br/><br/>
  <b>🚀 Machine Learning Zoomcamp 2026</b>
  <br/>
  <i>Learn. Build. Deploy. Scale.</i>
  <br/><br/>
  ☸️ <b>Docker + Kubernetes + Machine Learning</b>
</div>
