# 🚀 DataTalksClub ML Zoomcamp 2026
# Module 10 · Kubernetes

<div align="center">

![Kubernetes](https://img.shields.io/badge/Kubernetes-326CE5?style=for-the-badge&logo=kubernetes&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![TensorFlow](https://img.shields.io/badge/TensorFlow-FF6F00?style=for-the-badge&logo=tensorflow&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?style=for-the-badge&logo=flask&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)

**Complete Creative Revision Notes**  
✅ Practical deployment completed · 💯 22/22 checklist items

</div>

---

## 📋 Table of Contents

| # | Section | Icon |
|---|---------|------|
| 1 | [What is Kubernetes?](#1-what-is-kubernetes-) | ☸️ |
| 2 | [Important Kubernetes Concepts](#2-important-kubernetes-concepts-) | 🧩 |
| 3 | [Kubernetes Architecture](#3-kubernetes-architecture-) | 🏛️ |
| 4 | [Our Kubernetes Environment](#4-our-kubernetes-environment-) | 💻 |
| 5 | [Understanding Kubernetes YAML](#5-understanding-kubernetes-yaml-) | 📄 |
| 6 | [Our First Application – PING](#6-our-first-kubernetes-application--ping-) | 🏓 |
| 7 | [Kubernetes Services](#7-kubernetes-services-) | 🌐 |
| 8 | [Deploying TensorFlow Serving](#8-deploying-tensorflow-serving-to-kubernetes-) | 🧠 |
| 9 | [Deploying the Flask Gateway](#9-deploying-the-flask-gateway-to-kubernetes-) | 🌶️ |
| 10 | [Gateway Service](#10-gateway-service-) | 🌐 |
| 11 | [Testing Kubernetes Applications](#11-testing-kubernetes-applications-) | 🧪 |
| 12 | [`kubectl exec` – Entering a Container](#12-kubectl-exec--entering-a-container-) | 💻 |
| 13 | [Understanding gRPC](#13-understanding-grpc-in-our-deployment-) | ⚡ |
| 14 | [Docker Images & KIND](#14-understanding-docker-image-loading-and-kind-) | 📦 |
| 15 | [Scaling & Resource Management](#15-scaling-and-resource-management-) | ⚖️ |
| 16 | [Complete ML Deployment Architecture](#16-complete-ml-deployment-architecture-) | 🏗️ |
| 17 | [Important Commands Cheat Sheet](#17-important-kubernetes-commands--revision-sheet-) | ⌨️ |
| 18 | [Troubleshooting](#18-troubleshooting-concepts-) | 🛠️ |
| 19 | [Service Load Balancing & gRPC](#19-kubernetes-service-load-balancing-and-grpc-) | ⚖️ |
| 20 | [Final Practical Checklist](#20-final-practical-checklist-) | ✅ |
| 21 | [Key Differences to Remember](#21-important-differences-to-remember-) | 🧠 |
| 22 | [Short Revision Summary](#22-short-revision-summary-) | 📝 |
| 23 | [Preparing for GitHub](#23-preparing-this-project-for-github-) | 📤 |
| 24 | [Final Learning Takeaway](#24-final-learning-takeaway-) | 🎓 |

---

## 1. What is Kubernetes? ☸️

> **Kubernetes (K8s)** is an open-source container orchestration platform.  
> In simple words: **Kubernetes manages applications running inside containers.**

Imagine you have a Machine Learning model packaged inside a Docker container.  
Docker helps you package and run the application.  
But what happens when:

- 💥 The application crashes?
- 📈 You need multiple copies of the application?
- 🔗 You need to connect multiple containers?
- 🌍 You need to expose your application to users?
- ⚙️ You need to manage CPU and memory?

**Kubernetes automates the deployment, scaling and management of containerised applications.**

### 1.1 Docker vs Kubernetes 🐳 vs ☸️

| Docker 🐳 | Kubernetes ☸️ |
|-----------|----------------|
| Builds container images | Manages containerised applications |
| Runs containers | Manages **Pods** |
| Packages applications | Deploys applications |
| Provides container networking | Manages communication between Pods and Services |
| Uses Dockerfiles | Uses Kubernetes YAML configuration |

> 💡 **Golden Rule**  
> **Docker** = Containerisation  
> **Kubernetes** = Container orchestration  
> They work beautifully together.

---

## 2. Important Kubernetes Concepts 🧩

### 2.1 Cluster 🌐
A **Kubernetes Cluster** is a group of machines that run and manage applications.  
Think of it as the entire Kubernetes universe.

### 2.2 Node 🖥️
A **Node** is a machine inside a Kubernetes cluster.  
It provides computing resources.  
Can be a physical machine or a virtual machine.

### 2.3 Pod 📦
A **Pod** is the smallest deployable unit in Kubernetes.  
A Pod contains one or more containers.

In our project:
- One Pod runs **TensorFlow Serving**
- Another Pod runs our **Flask Gateway**

### 2.4 Deployment 🚀
A **Deployment** tells Kubernetes:
- Which Docker image to use
- How many Pods to run
- Which labels to apply
- Which resources to allocate

```yaml
replicas: 1
```

If a Pod crashes, Kubernetes creates a replacement automatically.

### 2.5 Service 🔌
A **Service** provides a **stable network address** for accessing Pods.  
Pod IPs can change when Pods are recreated.  
Services solve this by giving a permanent endpoint.

### 2.6 Namespace 🗂️
A **Namespace** logically separates resources inside a cluster.  
Our resources ran in the `default` namespace.

### 2.7 `kubectl` ⌨️
The command-line tool used to talk to Kubernetes.  
Create, inspect, update and delete resources with it.

---

## 3. Kubernetes Architecture 🏛️

![Kubernetes Architecture](https://raw.githubusercontent.com/vickyrocks-torvaldshugefan/Machine-Learning/main/10-Kubernetes/images/kubernetes-architecture.png)

```text
+-------------------------------------------------------------------+
|                        KUBERNETES CLUSTER                         |
|                                                                   |
|  +-----------------------------+   +---------------------------+  |
|  |        CONTROL PLANE        |   |        WORKER NODE        |  |
|  |                             |   |                           |  |
|  |  • API Server               |   |  • Kubelet                |  |
|  |  • Scheduler                |<->|  • Container Runtime      |  |
|  |  • Controller Manager       |   |  • Network Components     |  |
|  |  • etcd                     |   |  • Pods (Containers)      |  |
|  +-----------------------------+   +---------------------------+  |
+-------------------------------------------------------------------+
```

### 🧠 Control Plane
The brain of the cluster.

| Component | Role |
|-----------|------|
| **API Server** | Receives all Kubernetes commands and requests |
| **Scheduler** | Decides which Node should run a Pod |
| **Controller Manager** | Maintains the desired state of resources |
| **etcd** | Stores cluster configuration and state |

### ⚙️ Worker Node
Where your applications actually run.

| Component | Role |
|-----------|------|
| **Kubelet** | Talks to the control plane and ensures Pods run |
| **Container Runtime** | Runs the containers |
| **Network Components** | Enable communication between Pods and Services |

> Our environment used **Docker Desktop Kubernetes** — a local cluster.  
> No AWS or cloud cluster was required for this exercise.

---

## 4. Our Kubernetes Environment 💻

| Component | Purpose |
|-----------|---------|
| 🪟 **Windows** | Operating system |
| 🐳 **Docker Desktop** | Builds and manages Docker images |
| ☸️ **Docker Desktop Kubernetes** | Runs our local Kubernetes cluster |
| ⌨️ **kubectl** | Communicates with Kubernetes |
| 📝 **VS Code** | Edits YAML and Python files |
| 📓 **Jupyter Notebook** | Stores learning notes |
| 🧠 **TensorFlow Serving** | Serves our trained ML model |
| 🌶️ **Flask** | Provides the prediction API |

**Active context:**
```bash
kubectl config current-context
# → docker-desktop
```

**Nodes:**
```bash
kubectl get nodes
# → Ready control-plane Node
```

---

## 5. Understanding Kubernetes YAML 📄

Kubernetes uses YAML files to describe the **desired state** of resources.

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: example-deployment
spec:
  replicas: 1
```

| Field | Purpose |
|-------|---------|
| `apiVersion` | Kubernetes API version |
| `kind` | Type of resource |
| `metadata` | Resource name and labels |
| `spec` | Desired configuration |
| `replicas` | Number of Pods |

> 💡 **Key Distinction**  
> `metadata` → describes the Kubernetes resource  
> `spec` → describes the desired state

### 5.1 Deployment + Service Example 🧩

**Deployment**
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: example-deployment
spec:
  replicas: 1
  selector:
    matchLabels:
      app: example
  template:
    metadata:
      labels:
        app: example
    spec:
      containers:
      - name: example
        image: example:v1
        ports:
        - containerPort: 9696
```

**Matching Service**
```yaml
apiVersion: v1
kind: Service
metadata:
  name: example-service
spec:
  type: ClusterIP
  selector:
    app: example
  ports:
  - port: 80
    targetPort: 9696
```

**How they connect:**
1. Deployment Pod template has label `app: example`
2. Service selector matches `app: example`
3. Client connects to Service on port `80`
4. Service forwards traffic to container port `9696`

```bash
kubectl apply -f deployment.yaml
kubectl apply -f service.yaml
```

---

## 6. Our First Kubernetes Application – PING 🏓

Before the ML model, we deployed a simple Python app.

```text
10-Kubernetes/
└── simple-service/
    ├── Dockerfile
    ├── ping.py
    ├── Pipfile
    ├── Pipfile.lock
    ├── deployment.yaml
    └── service.yaml
```

### 6.1 `ping.py` 🐍
A tiny Flask app that returns `PONG` on `/ping`.

### 6.2 Build the image
```bash
docker build -t ping:v001 .
```

### 6.3 Deployment
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: ping-deployment
spec:
  replicas: 1
  selector:
    matchLabels:
      app: ping
  template:
    metadata:
      labels:
        app: ping
    spec:
      containers:
      - name: ping
        image: ping:v001
        ports:
        - containerPort: 9696
```

> ⚠️ `selector.matchLabels` **must** match the Pod template labels.

### 6.4 Apply & Test
```bash
kubectl apply -f deployment.yaml
kubectl get deployments
kubectl get pods
```

Port-forward:
```bash
kubectl port-forward pod/NAME-OF-POD 9696:9696
```

```powershell
curl.exe http://localhost:9696/ping
# → PONG
```

---

## 7. Kubernetes Services 🌐

A **Service** gives Pods a stable network endpoint.

**Why?**  
If a Pod dies and is recreated, its IP changes.  
A Service keeps the address stable and routes traffic to healthy Pods.

### 7.1 Service Types 🔀

| Type | Purpose |
|------|---------|
| `ClusterIP` | Internal access within the cluster |
| `NodePort` | Exposes Service through a Node port |
| `LoadBalancer` | Exposes Service through a load-balancer |
| `ExternalName` | Maps a Service to an external DNS name |

- **Model Service** → `ClusterIP` (internal only)
- **Gateway Service** → `LoadBalancer` (external access)

### 7.2 PING Service
```yaml
apiVersion: v1
kind: Service
metadata:
  name: ping
spec:
  type: LoadBalancer
  selector:
    app: ping
  ports:
  - port: 80
    targetPort: 9696
```

```bash
kubectl apply -f service.yaml
kubectl get services
```

**Test via Service:**
```bash
kubectl port-forward service/ping 8080:80
curl.exe http://localhost:8080/ping
# → PONG
```

**Difference:**
- Pod forward → `localhost:9696` → Pod:9696
- Service forward → `localhost:8080` → Service:80 → Pod:9696

---

## 8. Deploying TensorFlow Serving to Kubernetes 🧠

We moved from PING to a real clothing classification model.

**Image used:**
```text
zoomcamp-10-model:xception-v4-001
```
(TensorFlow Serving 2.15.1 + clothing model)

### 8.1 Why TensorFlow Serving?
Instead of loading the model inside every app, we run TensorFlow Serving separately.

**Architecture:**
1. **TensorFlow Serving** → performs inference  
2. **Flask Gateway** → receives requests and talks to TF Serving

### 8.2 Project structure
```text
10-Kubernetes/
└── kube-config/
    ├── model-deployment.yaml
    ├── model-service.yaml
    ├── gateway-deployment.yaml
    └── gateway-service.yaml
```

### 8.3 Model Deployment
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: tf-serving-clothing-model
spec:
  replicas: 1
  selector:
    matchLabels:
      app: tf-serving-clothing-model
  template:
    metadata:
      labels:
        app: tf-serving-clothing-model
    spec:
      containers:
      - name: tf-serving-clothing-model
        image: zoomcamp-10-model:xception-v4-001
        resources:
          limits:
            memory: "512Mi"
            cpu: "500m"
        ports:
        - containerPort: 8500
```

| Field | Meaning |
|-------|---------|
| `replicas: 1` | One model Pod |
| `memory: 512Mi` | Max memory |
| `cpu: 500m` | Half a CPU core |
| `containerPort: 8500` | gRPC port |

**CPU units:**  
`1000m` = 1 core · `500m` = 0.5 core · `100m` = 0.1 core

### 8.4 Apply
```bash
kubectl apply -f model-deployment.yaml
kubectl get pods
# → tf-serving-clothing-model-...  1/1  Running
```

### 8.5 Model Service (ClusterIP)
```yaml
apiVersion: v1
kind: Service
metadata:
  name: tf-serving-clothing-model
spec:
  type: ClusterIP
  selector:
    app: tf-serving-clothing-model
  ports:
  - port: 8500
    targetPort: 8500
```

```bash
kubectl apply -f model-service.yaml
kubectl get endpoints tf-serving-clothing-model
# → 10.244.0.6:8500
```

### 8.6 Direct Test
```bash
kubectl port-forward service/tf-serving-clothing-model 8500:8500
```

Local Gateway talked to `localhost:8500` and returned:
```text
pants: 9.903783798217773
```

---

## 9. Deploying the Flask Gateway to Kubernetes 🌶️

Now both applications live inside Kubernetes.

### 9.1 Request Flow
```text
👤 User
  │
  ▼
🌶️ Flask Gateway
  │
  ▼
🧠 TensorFlow Serving
  │
  ▼
👕 Clothing ML Model
  │
  ▼
🎯 Prediction
```

### 9.2 Gateway Deployment
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: gateway
spec:
  selector:
    matchLabels:
      app: gateway
  template:
    metadata:
      labels:
        app: gateway
    spec:
      containers:
      - name: gateway
        image: zoomcamp-10-gateway:002
        resources:
          limits:
            memory: "128Mi"
            cpu: "100m"
        ports:
        - containerPort: 9696
        env:
        - name: TF_SERVING_HOST
          value: tf-serving-clothing-model.default.svc.cluster.local:8500
```

### 9.3 The Magic of `TF_SERVING_HOST` 🌐

```text
tf-serving-clothing-model.default.svc.cluster.local:8500
```

| Part | Meaning |
|------|---------|
| `tf-serving-clothing-model` | Service name |
| `default` | Namespace |
| `svc` | Kubernetes Service |
| `cluster.local` | Cluster DNS domain |
| `8500` | gRPC port |

**General format:**
```text
service-name.namespace.svc.cluster.local
```

> Never use `localhost:8500` inside the Gateway Pod.  
> `localhost` only refers to the same container.

```bash
kubectl apply -f gateway-deployment.yaml
kubectl get pods
# Both Pods Running 🎉
```

---

## 10. Gateway Service 🌐

```yaml
apiVersion: v1
kind: Service
metadata:
  name: gateway
spec:
  type: LoadBalancer
  selector:
    app: gateway
  ports:
  - port: 80
    targetPort: 9696
```

| Service | Type | Port |
|---------|------|------|
| `tf-serving-clothing-model` | ClusterIP | 8500 |
| `gateway` | LoadBalancer | 80 |

> 💡 Model Service = internal only  
> Gateway Service = external access point

---

## 11. Testing Kubernetes Applications 🧪

### 11.1 Through the Gateway Service
```bash
kubectl port-forward service/gateway 8080:80
```

```python
import requests

url = 'http://localhost:8080/predict'
data = {'url': 'http://bit.ly/mlbookcamp-pants'}

result = requests.post(url, json=data).json()
print(result)
```

**Result:**
```text
pants: 9.903783798217773
shorts: 3.2411563396453857
```

### 11.2 Directly to the Gateway Pod
```bash
kubectl port-forward gateway-5c765bc97-8ngcw 9696:9696
```

Same prediction confirmed.

### 11.3 Comparison
- **Service test** → tests routing + application  
- **Pod test** → useful for troubleshooting a specific Pod

---

## 12. `kubectl exec` – Entering a Container 💻

```bash
kubectl exec -it gateway-5c765bc97-8ngcw -- bash
# root@gateway-...:/app#
```

| Part | Meaning |
|------|---------|
| `kubectl exec` | Execute inside a container |
| `-i` | Keep stdin open |
| `-t` | Allocate interactive terminal |
| `--` | Separates kubectl args from the command |
| `bash` | Start a shell |

```bash
echo $TF_SERVING_HOST
# → tf-serving-clothing-model.default.svc.cluster.local:8500
```

```bash
hostname
exit
```

Perfect for debugging environment variables, files, and configuration.

---

## 13. Understanding gRPC in our Deployment ⚡

```text
🌶️ Flask Gateway
      │
      │ gRPC
      ▼
🧠 TensorFlow Serving
      │
      ▼
👕 Clothing Model
```

| Term | Meaning |
|------|---------|
| **gRPC** | High-performance RPC framework |
| **Protocol Buffers** | Structured data serialisation |
| **Stub** | Client-side object for remote methods |
| **Predict** | TensorFlow Serving prediction method |

```python
pb_response = stub.Predict(pb_request, timeout=20.0)
```

gRPC commonly uses HTTP/2 under the hood.

---

## 14. Understanding Docker Image Loading and KIND 📦

KIND (Kubernetes IN Docker) needs:
```bash
kind load docker-image zoomcamp-10-gateway:002
```

We used **Docker Desktop Kubernetes**, so images were available without the KIND CLI.

### 14.1 Rebuilding Local Images 🔧

```powershell
cd ...\10-Kubernetes\docker-compose

docker build -f image-model.dockerfile -t zoomcamp-10-model:xception-v4-001 .
docker build -f image-gateway.dockerfile -t zoomcamp-10-gateway:002 .

docker images
```

> Images live in the local Docker store, not in the Git repository.  
> Rebuild them on a new machine before deploying.

---

## 15. Scaling and Resource Management ⚖️

```bash
kubectl scale deployment ping-deployment --replicas=0   # stop
kubectl scale deployment ping-deployment --replicas=1   # start
kubectl scale deployment ping-deployment --replicas=3   # scale out
```

### Resource Limits

| Application | Memory | CPU |
|-------------|--------|-----|
| TensorFlow Serving | 512Mi | 500m |
| Gateway | 128Mi | 100m |

Useful on machines with limited RAM (e.g. 8 GB).

---

## 16. Complete ML Deployment Architecture 🏗️

```text
+-------------------------------------------------------------------+
| 🪟 Windows machine                                                |
| Python test.py sends an image URL                                 |
+-------------------------------------------------------------------+
                                  │
                                  ▼
+-------------------------------------------------------------------+
| 🌐 Gateway Service                                                |
| LoadBalancer · Port 80                                            |
| Forwards traffic to Gateway Pods                                  |
+-------------------------------------------------------------------+
                                  │
                                  ▼
+-------------------------------------------------------------------+
| 🌶️ Gateway Deployment                                             |
| Flask · Port 9696                                                 |
| Processes prediction requests                                     |
+-------------------------------------------------------------------+
                                  │
               gRPC + Kubernetes DNS
                                  │
                                  ▼
+-------------------------------------------------------------------+
| 🔗 TensorFlow Serving Service                                     |
| ClusterIP · Port 8500                                             |
| Internal network endpoint                                         |
+-------------------------------------------------------------------+
                                  │
                                  ▼
+-------------------------------------------------------------------+
| 🧠 TensorFlow Serving Deployment                                  |
| TensorFlow Serving · Port 8500                                    |
| Loads and serves the clothing model                               |
+-------------------------------------------------------------------+
                                  │
                                  ▼
+-------------------------------------------------------------------+
| 👖 Clothing classification model                                  |
| PANTS — Highest score: 9.9038                                     |
+-------------------------------------------------------------------+
```

### How a Prediction Happens 🔄
1. 👤 User sends image URL via `test.py`
2. 🌐 Gateway Service routes to Gateway Pod
3. 🌶️ Flask receives `/predict`
4. 🖼️ Image is prepared
5. ⚡ Gateway calls TensorFlow Serving via gRPC
6. 🔍 Kubernetes DNS resolves the Model Service
7. 🧠 Model runs inference
8. 📊 Scores returned
9. 🎯 Flask sends result back to the user

---

## 17. Important Kubernetes Commands – Revision Sheet ⌨️

### Cluster
```bash
kubectl config current-context
kubectl config get-contexts
kubectl get nodes
```

### Deployments
```bash
kubectl get deployments
kubectl apply -f deployment.yaml
kubectl describe deployment gateway
kubectl scale deployment NAME --replicas=N
```

### Pods
```bash
kubectl get pods
kubectl describe pod POD-NAME
kubectl logs POD-NAME
kubectl logs -f POD-NAME
kubectl exec -it POD-NAME -- bash
```

### Services
```bash
kubectl get services
kubectl describe service gateway
kubectl get endpoints
kubectl get endpointslices
```

### Port Forwarding
```bash
kubectl port-forward service/tf-serving-clothing-model 8500:8500
kubectl port-forward service/gateway 8080:80
kubectl port-forward POD-NAME 9696:9696
```

---

## 18. Troubleshooting Concepts 🛠️

| Problem | Meaning | What to Check |
|---------|---------|---------------|
| `ContainerCreating` | Preparing container | Wait / inspect events |
| `ImagePullBackOff` | Cannot pull image | Image name & availability |
| `CrashLoopBackOff` | Repeated crashes | Logs |
| `Pending` | Not scheduled | Resources & events |
| `DEADLINE_EXCEEDED` | gRPC timeout | Connectivity, readiness, resources |
| `Connection refused` | Destination not listening | Service, Pod, ports |

**Useful commands:**
```bash
kubectl get pods
kubectl describe pod POD-NAME
kubectl logs POD-NAME
kubectl get services
kubectl get endpoints
```

> A Pod showing `Running` does not always mean the app is ready.  
> Always check the **READY** column.

---

## 19. Kubernetes Service Load Balancing and gRPC ⚖️

When you scale Gateway to 3 replicas:

```yaml
replicas: 3
```

Kubernetes Services balance **connections**, not individual RPC calls.  
Because gRPC often uses long-lived HTTP/2 connections, multiple requests on the same connection may hit the same Pod.  
Keep this in mind when scaling gRPC services.

---

## 20. Final Practical Checklist ✅

**Progress: 22/22** 💯

- [x] Enabled Docker Desktop Kubernetes
- [x] Verified the Kubernetes Node
- [x] Built and tested the PING Docker image
- [x] Created PING Deployment
- [x] Created PING Service
- [x] Tested PING using port forwarding
- [x] Scaled PING Deployment to zero
- [x] Verified TensorFlow Serving Docker image
- [x] Created `model-deployment.yaml`
- [x] Deployed TensorFlow Serving Pod
- [x] Created `model-service.yaml`
- [x] Verified model Service endpoints
- [x] Tested TensorFlow Serving through port forwarding
- [x] Ran Flask Gateway locally against TensorFlow Serving
- [x] Created `gateway-deployment.yaml`
- [x] Deployed Gateway Pod
- [x] Created `gateway-service.yaml`
- [x] Tested Gateway through its Service
- [x] Tested Gateway Pod directly
- [x] Entered Gateway container using `kubectl exec`
- [x] Verified `TF_SERVING_HOST` inside the container
- [x] Received successful clothing prediction

---

## 21. Important Differences to Remember 🧠

| Concept | Remember this |
|---------|---------------|
| **Docker image** | Package containing app + dependencies |
| **Container** | Running instance of an image |
| **Pod** | Kubernetes unit containing containers |
| **Deployment** | Manages Pods and desired replicas |
| **Service** | Stable network endpoint for Pods |
| **ClusterIP** | Internal Service access |
| **LoadBalancer** | External load-balancer exposure |
| **NodePort** | Exposes Service through a Node port |
| **kubectl** | Kubernetes CLI |
| **YAML** | Describes desired state |
| **gRPC** | Remote procedure communication |
| **Kubernetes DNS** | Finds Services by name |

---

## 22. Short Revision Summary 📝

1. **Kubernetes manages containerised applications.**  
   Docker builds images · Kubernetes deploys and manages them.

2. **Deployment manages Pods.**  
   Maintains the desired number of application Pods.

3. **Service connects applications.**  
   Gives Pods a stable network address even when IPs change.

4. **Kubernetes DNS enables internal communication.**  
   ```text
   tf-serving-clothing-model.default.svc.cluster.local:8500
   ```

5. **Our ML model successfully runs inside Kubernetes.**  
   TensorFlow Serving + Flask Gateway connected via Services, successful clothing prediction achieved.

---

### 🎯 Final Result of the Practical

**Successful end-to-end deployment**  
👖 **PANTS**: `9.9038` *(highest model logit)*

| Component | Status |
|-----------|--------|
| TensorFlow Serving Pod | ✅ Running |
| Gateway Pod | ✅ Running |
| TensorFlow Serving Service | ✅ Created |
| Gateway Service | ✅ Created |
| Prediction via Gateway Service | ✅ Successful |
| Prediction via direct Pod | ✅ Successful |
| `kubectl exec` inspection | ✅ Successful |

> 💡 Keep this notebook as your complete Module 10 revision reference.  
> You don’t need to memorise every YAML line — understand what each resource does and practise the important commands.  🚀

---

## 23. Preparing this Project for GitHub 📤

### ✅ Good files to commit
- `*.ipynb`, `*.md`, `*.yaml`
- `Dockerfile`, `*.dockerfile`
- `*.py`, `Pipfile`, `Pipfile.lock`
- Small config files (no secrets)

### 🚫 Keep out of GitHub
- `.ipynb_checkpoints/`, `__pycache__/`, `*.pyc`
- Virtual environments (`.venv/`, `venv/`)
- `.env` files, passwords, tokens, private kubeconfig
- Local Docker images, containers, cluster state, temporary logs

### Suggested `.gitignore`
```gitignore
# Python
__pycache__/
*.py[cod]
.venv/
venv/

# Jupyter
.ipynb_checkpoints/

# Secrets
.env
.env.*
!.env.example

# Kubernetes credentials
kubeconfig
*.kubeconfig

# Temporary
*.log
.DS_Store
```

> Large model files (`.h5`, SavedModel) should be handled carefully — document how to download/recreate them instead of committing huge binaries.

---

## 24. Final Learning Takeaway 🎓

The central idea of this module is that **Kubernetes manages the lifecycle and communication of containerised applications**.

We started with a simple PING service, then deployed TensorFlow Serving and a Flask Gateway as separate workloads.  
Deployments kept the Pods alive, Services provided stable network endpoints, and Kubernetes DNS let the Gateway find the model service.

The most valuable outcome is **not** memorising every command.  
It is understanding how the pieces fit together and being able to inspect, test, and troubleshoot the deployment.

**Module 10 practical: completed locally using Docker Desktop Kubernetes.** 🚀

---

<div align="center">

**Made with ❤️ for DataTalksClub Zoomcamp**  
Keep building · Keep shipping · Keep learning

</div>
