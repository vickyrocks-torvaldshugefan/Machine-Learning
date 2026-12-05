# 🚀 Serverless Machine Learning — Image Classification

> **From Deep Learning Models to Containerized Serverless Inference**  
> 📍 Repository Module: [`09-Serverless`](https://github.com/vickyrocks-torvaldshugefan/Machine-Learning/tree/main/09-Serverless)

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10%20%7C%203.11%20%7C%203.13-3776AB?logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/Keras-TensorFlow-D00000?logo=keras&logoColor=white" alt="Keras" />
  <img src="https://img.shields.io/badge/PyTorch-ONNX%20Runtime-EE4C2C?logo=pytorch&logoColor=white" alt="PyTorch & ONNX" />
  <img src="https://img.shields.io/badge/TFLite-AWS%20SAM-FF9900?logo=amazonaws&logoColor=white" alt="TFLite & AWS SAM" />
  <img src="https://img.shields.io/badge/Docker-Containerized-2496ED?logo=docker&logoColor=white" alt="Docker" />
  <img src="https://img.shields.io/badge/Jupyter-Notebook-F37626?logo=jupyter&logoColor=white" alt="Jupyter" />
</p>

This repository explores three end-to-end approaches to deploying deep learning image classification models—moving from experimentation in **Jupyter Notebooks** to **lightweight, containerized serverless inference** using **Keras**, **PyTorch + ONNX Runtime**, **TensorFlow Lite**, **Docker**, **AWS Lambda**, and **AWS SAM**.

---

## 🧭 Project Roadmap & Comparison

| Track | Model / Format | Inference Runtime | Deployment Stack | Classes |
| :--- | :--- | :--- | :--- | :--- |
| 🧠 **1. Keras** | Keras SavedModel / Converted Format | TensorFlow / Keras Runtime | Docker + AWS Lambda | Custom / Clothing Classes |
| 🔥 **2. PyTorch + ONNX** | MobileNetV2 (`clothing_classifier_mobilenet_v2_latest.onnx`) | ONNX Runtime (`CPUExecutionProvider`) | Docker + AWS Lambda | 10 Clothing Categories |
| ⚡ **3. TFLite + SAM** | MobileNet V1 (`mobilenet_v1_1.0_224.tflite`) | TFLite Runtime | AWS SAM CLI + Docker | 1,000 ImageNet Categories |

---

## 🏗️ Overall Serverless Inference Architecture

```mermaid
flowchart TD
    A["📓 Jupyter Notebooks<br/>Experimentation & Prototyping"] --> B["🧠 Keras"]
    A --> C["🔥 PyTorch → ONNX"]
    A --> D["⚡ TensorFlow Lite"]

    B --> E["Model Inference"]
    C --> F["ONNX Runtime<br/>(CPUExecutionProvider)"]
    D --> G["TFLite Runtime<br/>(MobileNet V1)"]

    E --> H["🐳 Docker Image"]
    F --> H
    G --> I["⚡ AWS SAM CLI"]

    H --> J["☁️ AWS Lambda Container<br/>(Runtime Interface Emulator)"]
    I --> K["🐳 Local SAM Lambda Container"]

    J --> L["📊 Logits & Softmax Predictions"]
    K --> L
```

---

## 📂 Complete Repository Structure

```text
09-Serverless/
├── Keras/
│   ├── keras_model.ipynb
│   ├── convert-saved-model.py
│   ├── lambda_function.py
│   ├── Dockerfile
│   └── test.py
├── PyTorch/
│   ├── Pytorch.ipynb
│   ├── clothing_classifier_mobilenet_v2_latest.onnx
│   ├── lambda_function.py
│   ├── Dockerfile
│   └── test.py
└── SAM-Local/
    ├── TFLite-SAM.ipynb
    ├── template.yaml
    ├── samconfig.toml
    └── tflite-sam-app/
        └── hello_world/
            ├── app.py
            ├── Dockerfile
            ├── requirements.txt
            ├── labels.txt
            └── mobilenet_v1_1.0_224.tflite
```

---

## 🧠 Track 1: Keras — Image Classification

A containerized inference workflow that takes a Keras model from notebook experimentation, converts it into a deployment-ready format, and runs it inside an AWS Lambda-compatible Docker container.

### 📁 Project Files (`Keras/`)
- `keras_model.ipynb` — Notebook for training, loading, and testing the Keras model.
- `convert-saved-model.py` — Script to convert the saved model into the target deployment format.
- `lambda_function.py` — AWS Lambda handler for image decoding, preprocessing, and prediction.
- `Dockerfile` — Container definition packaging the model and inference handler.
- `test.py` — Client test script for invoking the local Docker Lambda endpoint.

### 🔧 Workflow
1. **Experiment** with the model in `keras_model.ipynb`.
2. **Convert** the saved model using `convert-saved-model.py`.
3. **Prepare** the Lambda inference handler in `lambda_function.py`.
4. **Build & Run** the Docker container image.
5. **Test** the containerized inference endpoint with `test.py`.

---

## 🔥 Track 2: PyTorch + ONNX Runtime — Clothing Image Classification

A lightweight clothing image classifier powered by a **MobileNetV2**-based model exported to **ONNX** (`clothing_classifier_mobilenet_v2_latest.onnx`). Exporting to ONNX allows fast CPU inference via **ONNX Runtime** without bundling PyTorch inside the production container.

### 🧠 Model & Input Specifications
- **Model File:** `clothing_classifier_mobilenet_v2_latest.onnx`
- **Input Tensor:** `224 × 224` RGB image (`NCHW` float32, ImageNet mean/std normalized)
- **Runtime:** ONNX Runtime (`CPUExecutionProvider`)
- **10 Target Classes:** `dress` · `hat` · `longsleeve` · `outwear` · `pants` · `shirt` · `shoes` · `shorts` · `skirt` · `t-shirt`

### 📊 ONNX Inference Pipeline

```mermaid
flowchart LR
    A["🖼️ Input Image<br/>(URL or Base64)"] --> B["🧹 RGB + Resize 224×224<br/>+ Normalize"]
    B --> C["🧠 ONNX Model<br/>(MobileNetV2)"]
    C --> D["📊 Raw Logits"]
    D --> E["🔢 Stable Softmax"]
    E --> F["👕 Predicted Class<br/>(~97.68% pants)"]
```

### 1️⃣ Local Jupyter Setup (Python 3.11)

Install the lightweight ONNX inference dependencies:

```python
%pip install onnxruntime numpy pillow requests
```

*(Optional)* Install CPU-only PyTorch separately for model training or export experiments:

```python
%pip install torch torchvision --index-url [https://download.pytorch.org/whl/cpu](https://download.pytorch.org/whl/cpu)
```

### 2️⃣ Run Inference & Softmax in Jupyter

```python
import io
import numpy as np
import onnxruntime as ort
import requests
from PIL import Image

session = ort.InferenceSession(
    "clothing_classifier_mobilenet_v2_latest.onnx",
    providers=["CPUExecutionProvider"],
)

input_name = session.get_inputs()[0].name
output_name = session.get_outputs()[0].name

classes = [
    "dress",
    "hat",
    "longsleeve",
    "outwear",
    "pants",
    "shirt",
    "shoes",
    "shorts",
    "skirt",
    "t-shirt",
]

# Download and resize test image
img_url = "[http://bit.ly/mlbookcamp-pants](http://bit.ly/mlbookcamp-pants)"
response = requests.get(img_url)
response.raise_for_status()

img = Image.open(io.BytesIO(response.content)).convert("RGB")
img = img.resize((224, 224), Image.NEAREST)


def preprocess(pil_img):
    x = np.array(pil_img, dtype="float32") / 255.0

    mean = np.array([0.485, 0.456, 0.406], dtype="float32")
    std = np.array([0.229, 0.224, 0.225], dtype="float32")

    x = (x - mean) / std
    x = np.transpose(x, (2, 0, 1))
    x = np.expand_dims(x, axis=0)
    return x


X = preprocess(img)
logits = session.run([output_name], {input_name: X})[0][0]

# Numerically stable Softmax
exp_logits = np.exp(logits - np.max(logits))
proba = exp_logits / exp_logits.sum()

idx = np.argmax(proba)
print("Scores:", dict(zip(classes, proba)))
print("Prediction:", classes[idx])
print("Probability:", f"{proba[idx] * 100:.2f}%")
```

> **Test Result:** On the sample pants image, the model predicts **`pants`** with approximately **`97.68%`** Softmax confidence. *(Note: Softmax values represent relative confidence scores across the 10 classes rather than calibrated probabilities.)*

### 3️⃣ AWS Lambda Function (`PyTorch/lambda_function.py`)

Accepts either an `image_base64` string or an image `url`, preprocesses the image, and returns raw logits per class:

```python
import base64
from io import BytesIO
from urllib import request

import numpy as np
import onnxruntime as ort
from PIL import Image

session = ort.InferenceSession(
    "clothing_classifier_mobilenet_v2_latest.onnx",
    providers=["CPUExecutionProvider"],
)

input_name = session.get_inputs()[0].name
output_name = session.get_outputs()[0].name

classes = [
    "dress",
    "hat",
    "longsleeve",
    "outwear",
    "pants",
    "shirt",
    "shoes",
    "shorts",
    "skirt",
    "t-shirt",
]


def prepare_image(img, target_size=(224, 224)):
    if img.mode != "RGB":
        img = img.convert("RGB")
    return img.resize(target_size, Image.NEAREST)


def preprocess(img):
    x = np.array(img, dtype="float32") / 255.0

    mean = np.array([0.485, 0.456, 0.406], dtype="float32")
    std = np.array([0.229, 0.224, 0.225], dtype="float32")

    x = (x - mean) / std
    x = np.transpose(x, (2, 0, 1))
    x = np.expand_dims(x, axis=0)
    return x


def predict(img):
    img = prepare_image(img, target_size=(224, 224))
    X = preprocess(img)
    logits = session.run([output_name], {input_name: X})[0][0].tolist()
    return dict(zip(classes, logits))


def lambda_handler(event, context):
    if "image_base64" in event:
        img_bytes = base64.b64decode(event["image_base64"])
        img = Image.open(BytesIO(img_bytes))
    else:
        with request.urlopen(event["url"]) as resp:
            img = Image.open(BytesIO(resp.read()))

    return predict(img)
```

### 4️⃣ Dockerfile (`PyTorch/Dockerfile`)

Keep `clothing_classifier_mobilenet_v2_latest.onnx`, `lambda_function.py`, and `Dockerfile` in the same directory:

```dockerfile
FROM public.ecr.aws/lambda/python:3.13

RUN pip install --no-cache-dir onnxruntime pillow numpy

COPY clothing_classifier_mobilenet_v2_latest.onnx ./
COPY lambda_function.py ./

CMD ["lambda_function.lambda_handler"]
```

### 5️⃣ Build, Run & Test Locally with Docker

Build and start the container using the AWS Lambda Runtime Interface Emulator (`localhost:8080`):

```bash
docker build -t clothing-onnx .
docker run -d --rm --name clothing-container -p 8080:8080 clothing-onnx
docker ps
```

Send a Base64-encoded image (or JSON `{"url": "..."}`) and convert returned logits to Softmax probabilities (`PyTorch/test.py`):

```python
import base64
import numpy as np
import requests

img_url = "[http://bit.ly/mlbookcamp-pants](http://bit.ly/mlbookcamp-pants)"
response = requests.get(img_url)
response.raise_for_status()

img_b64 = base64.b64encode(response.content).decode("utf-8")
url = "http://localhost:8080/2015-03-31/functions/function/invocations"

result = requests.post(url, json={"image_base64": img_b64})
result.raise_for_status()
predictions = result.json()

# Convert returned logits to probabilities
logits = np.array(list(predictions.values()))
exp_logits = np.exp(logits - np.max(logits))
proba = exp_logits / exp_logits.sum()

probabilities = dict(zip(predictions.keys(), proba))
print(probabilities)

idx = np.argmax(proba)
print("Prediction:", list(predictions.keys())[idx])
print("Probability:", f"{proba[idx] * 100:.2f}%")
```

Run the test:

```bash
python test.py
```

### 6️⃣ Stop & Clean Up Docker Resources

```bash
docker stop clothing-container
docker rmi clothing-onnx
docker system df

# Caution: removes ALL unused Docker images, containers, networks, and cache system-wide
docker system prune -a -f
```

---

## ⚡ Track 3: TensorFlow Lite + AWS SAM — Serverless Inference

A serverless inference workflow using **TensorFlow Lite Runtime**, a pretrained **MobileNet V1** model (`mobilenet_v1_1.0_224.tflite`), and **AWS Serverless Application Model (SAM) CLI**. Unlike the custom 10-class clothing classifier, this model predicts across **1,000 ImageNet categories**.

### 🏗️ SAM Local Architecture

```mermaid
flowchart TD
    A["🖼️ Input Image"] --> B["📓 TFLite-SAM.ipynb"]
    B --> C["🔐 Base64 Encoding"]
    C --> D["📄 event.json"]
    D --> E["⚡ AWS SAM CLI<br/>(sam build & sam local invoke)"]
    E --> F["🐳 Docker Container"]
    F --> G["☁️ Lambda Runtime"]
    G --> H["🧠 TFLite MobileNet V1<br/>(224 × 224 RGB)"]
    H --> I["🏷️ labels.txt<br/>(1,000 ImageNet Classes)"]
    I --> J["📊 Top 5 Predictions"]
```

### 🔧 Execution Workflow
1. **Prepare the event payload:** Load an image in `TFLite-SAM.ipynb`, encode it into Base64, and save it to `event.json`.
2. **Build the SAM application:**
   ```bash
   sam build
   ```
3. **Invoke the Lambda function locally:**
   ```bash
   sam local invoke HelloWorldFunction --event event.json
   ```
4. **Run inference inside Lambda (`app.py`):**
   - Decodes the Base64 image and converts it to RGB (`224 × 224`).
   - Normalizes pixel values and runs TFLite Runtime inference.
   - Maps output scores to `labels.txt` and returns the **top 5 ImageNet predictions**.

### 📊 Example Output (Local Pants Image Test)

| ImageNet Category | Confidence Score |
| :--- | :--- |
| **Overskirt** | `29.23%` |
| **Jean / Blue jean** | `25.20%` |
| **Swimming trunks** | `7.28%` |
| **Pajama** | `5.75%` |
| **Hoopskirt** | `4.78%` |

---

## 🧰 Complete Technology Stack

| Category | Technologies |
| :--- | :--- |
| **Programming & Notebooks** | Python (`3.10`, `3.11`, `3.13`), Jupyter Notebook |
| **Deep Learning Frameworks** | Keras, PyTorch |
| **Model Formats** | SavedModel, ONNX (`.onnx`), TensorFlow Lite (`.tflite`) |
| **Inference Runtimes** | ONNX Runtime (`CPUExecutionProvider`), TFLite Runtime |
| **Image & Numerical Processing** | NumPy, Pillow, Requests |
| **Containers & Serverless** | Docker, AWS Lambda Container Images, Lambda RIE, AWS SAM CLI |

---

## 🎓 Key Learning Outcomes

- Exporting and converting trained deep learning models into portable inference formats (**SavedModel**, **ONNX**, **TFLite**).
- Running lightweight CPU inference without heavy training frameworks inside production containers.
- Implementing consistent image preprocessing (`RGB` conversion, resizing, normalization, tensor layout) across local notebooks and Lambda handlers.
- Understanding raw **logits** and numerically stable **Softmax** probability conversion.
- Packaging ML handlers in **Docker** using official AWS Lambda base images and testing via the **Lambda Runtime Interface Emulator (RIE)** and **AWS SAM CLI**.

> ⚠️ **Deployment Scope:** All projects in this module demonstrate local inference and Lambda-compatible container execution using Docker and AWS SAM CLI. Deploying to live AWS cloud infrastructure requires configuring AWS credentials, IAM roles, Amazon ECR repositories, and cloud resources.

---

<p align="center">
  🌱 <b>Learn</b> → 🛠️ <b>Build</b> → 🔄 <b>Convert</b> → 🐳 <b>Containerize</b> → ☁️ <b>Deploy</b><br/>
  <i>Exploring the journey from machine learning experimentation to serverless inference.</i>
</p>
