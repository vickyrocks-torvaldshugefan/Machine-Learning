# 💇‍♀️ Serverless Hair Classifier — ONNX & AWS Lambda (`HomeWork-9`)

![Python 3.13](https://img.shields.io/badge/Python-3.13-3776AB?style=for-the-badge&logo=python&logoColor=white)
![ONNX Runtime](https://img.shields.io/badge/ONNX_Runtime-1.23.2-005CED?style=for-the-badge&logo=onnx&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-Serverless_Container-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![AWS Lambda](https://img.shields.io/badge/AWS_Lambda-Container_Image-FF9900?style=for-the-badge&logo=awslambda&logoColor=white)
![Status](https://img.shields.io/badge/Status-Completed-2EA44F?style=for-the-badge)

> **End-to-end serverless deep learning inference pipeline** classifying hair type (`straight` vs. non-straight) from a remote image URL using `hair_classifier_v1.onnx`, `onnxruntime`, `Pillow`, and a `public.ecr.aws/lambda/python:3.13` Docker container.

---

## 🧭 System Architecture & Inference Flow

```mermaid
flowchart LR
    A["🌐 Remote JPEG<br/>(1024 x 1024)"] --> B["🖼️ prepare_image()<br/>Resize & Normalize"]
    B --> C["🔢 Input Tensor<br/>(1, 3, 200, 200) float"]
    C --> D["🧠 ONNX Runtime<br/>CPUExecutionProvider"]
    D --> E["📈 Raw Logit / Prob<br/>0.727697"]
    E --> F["🐳 AWS Lambda Container<br/>localhost:9000"]
    F --> G["📦 JSON Response<br/>straight: true (0.728)"]
```

---

## 📊 Homework Summary & Verified Results

| Question | Task & Scope | Output / Verified Answer | Status |
| :--- | :--- | :--- | :---: |
| **Q1 — Model Metadata** | Inspect ONNX input & output layers | Input `'input'`: `['s77', 3, 200, 200]` (`tensor(float)`)<br>Output `'output'`: `['s77', 1]` (`tensor(float)`) | ✅ |
| **Q2 — Image Preprocessing** | Resize `(1024, 1024)` image & inspect first pixel | Shape: `(1, 3, 200, 200)` · Target size: `200x200`<br>First pixel R channel `[0, 0, 0, 0]`: `-1.0561693` | ✅ |
| **Q3 — Normalized Input** | Download with `truststore` & round R channel | Shape: `(1, 3, 200, 200)` · Rounded value: **`-1.056`** | ✅ |
| **Q4 — Local ONNX Inference** | Run `hair_classifier_v1.onnx` locally | Raw output: `0.7276966571807861` · Rounded: **`0.728`** | ✅ |
| **Q5 — Lambda Base Image** | Inspect `FROM` instruction in `Dockerfile` | **`public.ecr.aws/lambda/python:3.13`** | ✅ |
| **Q6 — Container Invocation** | Invoke containerized Lambda via HTTP POST | Status `200` · `straight_probability`: `0.727697` · Rounded: **`0.728`** | ✅ |

---

## 🛠️ Tech Stack & Project Structure

### Core Technologies
* 🐍 **Runtime Base Image:** `public.ecr.aws/lambda/python:3.13`
* ⚡ **Inference Engine:** `onnxruntime==1.23.2` (`CPUExecutionProvider`)
* 🔢 **Array & Image Processing:** `numpy==2.3.3`, `Pillow==11.3.0`
* 🔒 **SSL Certificate Handling:** `truststore` (`0.10.1`) for local HTTPS image downloads
* 🐳 **Containerization:** Docker Desktop (`homework-serverless:latest`)

### Repository Files
```text
HomeWork-9/
├── 📓 HomeWork-9.ipynb              # Complete step-by-step notebook & outputs
├── 🐳 Dockerfile                    # AWS Lambda Python 3.13 container definition
├── 📋 requirements-lambda.txt       # Pinned runtime dependencies
├── ⚙️ lambda_function.py            # Image download, preprocessing & Lambda handler
├── 🧪 smoke_test.py                 # Local sanity check script
├── 🧠 hair_classifier_v1.onnx       # ONNX model graph
└── 💾 hair_classifier_v1.onnx.data  # External ONNX model weights
```

---

## 🚀 Quickstart & Reproduction Guide

### 1️⃣ Run Local Smoke Test
Verify local preprocessing and ONNX inference before building the container:
```bash
python smoke_test.py
```
**Output:**
```text
{'straight_probability': 0.727697, 'straight': True}
```

### 2️⃣ Build & Start the Lambda Docker Container
```bash
docker build -t homework-serverless .
docker run -d --rm --name hair-lambda -p 9000:8080 homework-serverless
```

### 3️⃣ Invoke the Local Lambda Endpoint
Send a POST request to the AWS Lambda Runtime Interface Emulator on port `9000`:
```bash
curl -X POST "http://localhost:9000/2015-03-31/functions/function/invocations" \
  -H "Content-Type: application/json" \
  -d '{"image_url": "[https://habrastorage.org/webt/yf/_d/ok/yf_dokzqy3vcritme8ggnzqlvwa.jpeg](https://habrastorage.org/webt/yf/_d/ok/yf_dokzqy3vcritme8ggnzqlvwa.jpeg)"}'
```
**Response:**
```json
{
  "statusCode": 200,
  "headers": {
    "Content-Type": "application/json"
  },
  "body": "{\"straight_probability\": 0.727697, \"straight\": true}"
}
```

### 4️⃣ Stop & Clean Up Containers / Images
```bash
docker stop hair-lambda 2>/dev/null || true
docker rmi homework-serverless
```

---

## 🔗 Reference

* 📘 **Notebook Link:** [HomeWork-9.ipynb](https://github.com/vickyrocks-torvaldshugefan/Machine-Learning/blob/main/HomeWork-9/HomeWork-9.ipynb)
