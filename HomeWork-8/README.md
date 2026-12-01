# 🌀 Curly vs Straight Hair Classification
### DataTalksClub Machine Learning Zoomcamp 2026 — Homework 8

[![Python](https://shields.io)](https://python.org)
[![PyTorch](https://shields.io)](https://pytorch.org)
[![Jupyter](https://shields.io)](https://jupyter.org)
[![View Notebook](https://shields.io)](https://github.com/vickyrocks-torvaldshugefan/Machine-Learning/blob/main/HomeWork-8/HomeWork8.ipynb)

A binary image classification project using **PyTorch** to distinguish between curly-haired and straight-haired people. This project explores CNN fundamentals, binary classification, model training, evaluation, and data augmentation.

---

## 📌 Project Overview

The goal of this homework is to build a deep learning model that classifies images into two categories:

- **Curly Hair** (`0`)
- **Straight Hair** (`1`)

A convolutional neural network (CNN) is trained on the image dataset, evaluated on unseen images, and then trained further using data augmentation to improve generalization.

## 📂 Dataset

The dataset was provided as part of the ML Zoomcamp Homework 8 assignment.

- **Download Link:** [data.zip](https://github.com)

| Split | Curly | Straight | Total |
| :--- | :---: | :---: | :---: |
| Training | 410 | 390 | 800 |
| Evaluation | 103 | 98 | 201 |
| **Total** | **513** | **488** | **1,001** |

> **Note:** One `.gif` file in the training directory is automatically ignored by PyTorch's `ImageFolder`.

## 🛠️ Technologies Used

- **Python** — Core programming language
- **PyTorch & Torchvision** — CNN model architecture, transforms, and training loop
- **NumPy** — Statistical calculations on training/evaluation metrics
- **Pillow (PIL)** — Image loading and processing
- **Jupyter Notebook** — Interactive experimentation (`HomeWork8.ipynb`)

## 🧠 Model Architecture

A custom CNN was implemented using PyTorch (`torch.nn.Module`):

| Layer | Configuration | Output Shape |
| :--- | :--- | :--- |
| **Input** | 3 × 200 × 200 RGB image | `(3, 200, 200)` |
| **Conv2d** | 32 filters, 3 × 3 kernel | `(32, 198, 198)` |
| **ReLU** | Activation function | `(32, 198, 198)` |
| **MaxPool2d** | 2 × 2 pooling | `(32, 99, 99)` |
| **Flatten** | Convert feature maps to 1D vector | `(313632,)` |
| **Linear** | Fully connected (64 neurons) | `(64,)` |
| **ReLU** | Activation function | `(64,)` |
| **Output** | Linear (1 neuron — raw logits) | `(1,)` |

- **Total Trainable Parameters:** `20,073,473`
- **Loss Function:** `BCEWithLogitsLoss()` (combines sigmoid activation and binary cross-entropy in a numerically stable way)
- **Optimizer:** `SGD` (`lr=0.002`, `momentum=0.8`)

## 🔄 Training Process

### Phase 1 — Baseline Training (10 Epochs)

**Image Preprocessing:**
- Resize to `200 × 200`
- Convert images to PyTorch tensors
- Normalize using ImageNet mean (`[0.485, 0.456, 0.406]`) and standard deviation (`[0.229, 0.224, 0.225]`)

**Baseline Results — Epoch 10:**

| Metric | Result |
| :--- | :---: |
| Training Loss | `0.2173` |
| Training Accuracy | `91.87%` |
| Evaluation Loss | `0.7970` |
| Evaluation Accuracy | `70.15%` |

*Takeaway:* The model achieved high training accuracy (`91.87%`), while evaluation accuracy trailed behind (`70.15%`), indicating **overfitting**.

---

### Phase 2 — Data Augmentation (10 Additional Epochs)

To improve generalization, training continued for 10 more epochs with randomized spatial transformations applied exclusively to the training set:

- `RandomRotation(50)`
- `RandomResizedCrop(200, scale=(0.9, 1.0), ratio=(0.9, 1.1))`
- `RandomHorizontalFlip()`
- `ToTensor()` & `Normalize()`

**Augmented Results — Epoch 10:**

| Metric | Result |
| :--- | :---: |
| Training Loss | `0.4875` |
| Training Accuracy | `75.88%` |
| Evaluation Loss | `0.6700` |
| Evaluation Accuracy | `65.67%` |

*Takeaway:* Peak evaluation accuracy climbed to **74.63%** during this phase. Data augmentation curbed overfitting and lowered evaluation loss, though validation accuracy still fluctuated across epochs.

## 📊 Homework Answers Summary

| Question | Metric / Detail | Answer |
| :--- | :--- | :---: |
| **Q1** | Loss Function | `BCEWithLogitsLoss` |
| **Q2** | Total Model Parameters | `20,073,473` |
| **Q3** | Median Baseline Training Accuracy | `0.80` |
| **Q4** | Baseline Training Loss Standard Deviation | `0.146` |
| **Q5** | Mean Augmented Evaluation Loss | `0.590` |
| **Q6** | Mean Evaluation Accuracy (Epochs 6–10) | `0.71` |

## 📁 Project Structure

```text
Machine-Learning/
└── HomeWork-8/
    ├── data/
    │   ├── train/
    │   │   ├── curly/
    │   │   └── straight/
    │   └── test/
    │       ├── curly/
    │       └── straight/
    ├── history_baseline.json
    ├── history_augmented.json
    ├── HomeWork8.ipynb
    └── README.md
```

## ▶️ How to Run

1. **Clone the repository and navigate to the Homework 8 folder:**
   ```bash
   git clone https://github.com
   cd Machine-Learning/HomeWork-8
   ```

2. **Install the required dependencies:**
   ```bash
   pip install torch torchvision numpy pillow jupyter
   ```

3. **Download and extract the dataset:**
   - **Linux / macOS / Colab:**
     ```bash
     wget https://github.com
     unzip data.zip
     ```
   - **Windows (PowerShell / CMD):**
     ```bash
     curl -L -O https://github.com
     tar -xf data.zip
     ```

4. **Launch Jupyter Notebook and run all cells:**
   ```bash
   jupyter notebook HomeWork8.ipynb
   ```

## 💡 Key Learnings

- Designing a custom CNN architecture and calculating spatial output dimensions and trainable parameters.
- Implementing binary image classification in PyTorch using raw logits and `BCEWithLogitsLoss`.
- Writing modular training and evaluation loops from scratch.
- Diagnosing overfitting by comparing training vs. validation loss and accuracy curves.
- Applying data augmentation (`torchvision.transforms`) to improve model generalization on unseen data.
- Ensuring reproducible experiments via fixed random seeds and deterministic PyTorch settings.

## 🎓 Course & Attribution

- **Course:** [DataTalks — Machine Learning Zoomcamp]

*Built as part of my journey through the Machine Learning Zoomcamp. Learning by implementing, experimenting, and understanding the fundamentals of deep learning.* 🚀

