<div align="center">

# 👕 Fashion Vision — Deep Learning with CNNs & Transfer Learning

**Teaching a computer to understand clothing, one image at a time.**

[![Python](https://img.shields.io/badge/Python-3.8+-blue?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![TensorFlow](https://img.shields.io/badge/TensorFlow-2.x-FF6F00?style=for-the-badge&logo=tensorflow&logoColor=white)](https://www.tensorflow.org/)
[![Keras](https://img.shields.io/badge/Keras-D00000?style=for-the-badge&logo=keras&logoColor=white)](https://keras.io/)
[![NumPy](https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white)](https://numpy.org/)
[![Architecture](https://img.shields.io/badge/Model-Xception-success?style=for-the-badge)](#)

*A practical deep-learning project exploring multi-class image classification using Convolutional Neural Networks (CNNs) and Transfer Learning.*

</div>

---

## 🎯 Project Objective

The goal of **Fashion Vision** is to build a robust image classification model capable of recognizing 10 distinct types of clothing from real-world images. 

Instead of training a deep neural network from scratch—which requires massive datasets and heavy compute—this project leverages **Transfer Learning**. By utilizing a pre-trained **Xception** architecture trained on ImageNet, we repurpose its rich, pre-learned visual feature extractors and adapt them specifically to our apparel classification task.

---

## 📂 Dataset Overview

This project uses the **Clothing Dataset Small**, split across training, validation, and testing sets:

| Split | Image Count | Purpose |
| :--- | :---: | :--- |
| **Training Set** | `3,068` | Model learning and weight updates |
| **Validation Set** | `341` | Hyperparameter tuning and checkpointing |
| **Test Set** | `373` | Final unbiased performance evaluation |
| **Total** | **`3,782`** | **10 Distinct Clothing Categories** |

### 🏷️ Classification Categories
`dress` · `hat` · `longsleeve` · `outwear` · `pants` · `shirt` · `shoes` · `shorts` · `skirt` · `t-shirt`

---

## 🧠 Tech Stack & Tools

* **Core Language:** Python
* **Deep Learning Frameworks:** TensorFlow, Keras
* **Pre-trained Backbone:** Xception (ImageNet weights)
* **Data Processing & Visualization:** NumPy, Matplotlib, Keras `ImageDataGenerator`

---

## ⚙️ Project Workflow

### 1. Image Processing & Pipeline
* Loaded clothing images dynamically using Keras utilities.
* Standardized image dimensions to match network input requirements (`150×150` and `299×299`).
* Converted images into NumPy arrays and applied Xception-specific pixel scaling/preprocessing.

### 2. Exploring Pre-trained CNNs
* Investigated how ImageNet architectures extract hierarchical visual features (edges, textures, shapes).
* Evaluated baseline predictions from the unmodified ImageNet Xception model to understand its out-of-the-box capabilities.

### 3. Transfer Learning Architecture
* Instantiated the **Xception** base model with pre-trained `imagenet` weights.
* Removed the original 1,000-class classification head (`include_top=False`).
* **Froze** the convolutional base layers to preserve learned representations.
* Appended a **Global Average Pooling** layer followed by a custom **Dense** classification head tailored to our 10 apparel classes.

### 4. Hyperparameter Experiments
Systematic experiments were conducted to measure the impact of architectural and training choices on validation accuracy:

| Experiment | Tested Configurations |
| :--- | :--- |
| **Learning Rate** | `0.0001`, `0.001`, `0.01`, `0.1` |
| **Hidden Layer Size** | `10`, `100`, `1000` neurons |
| **Dropout Rate** | `0.2`, `0.5` |
| **Image Resolution** | `150 × 150`, `299 × 299` |
| **Data Augmentation** | Random shifting, zooming, horizontal flipping, shearing |

### 5. Improving Generalization
To prevent overfitting on the smaller dataset and maximize real-world accuracy, the following techniques were integrated:
* **Data Augmentation:** Synthetically expanded training diversity via geometric transformations.
* **Dropout:** Prevented co-adaptation of neurons in the dense layers.
* **Global Average Pooling:** Minimized parameter count before the final classifier.
* **Model Checkpointing:** Automatically saved the model weights achieving the highest validation accuracy.
* **Early Stopping:** Halted training once validation metrics plateaued to save compute and prevent overfitting.

---

## 📊 Final Model & Results

### 🏆 Winning Configuration
* **Base Architecture:** Xception (`ImageNet` weights)
* **Input Resolution:** `299 × 299`
* **Dense Hidden Layer:** `100` neurons (`ReLU` activation)
* **Regularization:** Dropout (`0.2`) + Data Augmentation
* **Optimizer:** Adam (`learning_rate = 0.001`)
* **Batch Size:** `32`
* **Callbacks:** Early Stopping & Model Checkpointing

### 📈 Test Set Performance
Evaluated on the unseen **373 test images**, the final model achieved strong generalization across all 10 categories:

| Metric | Result |
| :--- | :---: |
| **Test Accuracy** | **`91.69%`** |
| **Test Loss** | **`0.2593`** |
| **Evaluated Images** | `373` |

---

## 🔍 Making Predictions (Inference)

Once trained, the best-performing `.keras` model can be loaded to run inference on unseen clothing images. The network outputs a probability distribution across the 10 classes, selecting the highest-scoring category as the final prediction.

```python
import numpy as np
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.image import load_img, img_to_array
from tensorflow.keras.applications.xception import preprocess_input

# 1. Load the saved model
model = load_model("fashion_xception_best.keras")

classes = [
    "dress", "hat", "longsleeve", "outwear", "pants",
    "shirt", "shoes", "shorts", "skirt", "t-shirt"
]

# 2. Load and preprocess a sample image
img = load_img("sample_pants.jpg", target_size=(299, 299))
x = img_to_array(img)
x = np.expand_dims(x, axis=0)
x = preprocess_input(x)

# 3. Predict
preds = model.predict(x)
predicted_class = classes[np.argmax(preds[0])]

print(f"Predicted Category: {predicted_class}")
# Output -> Predicted Category: pants
```

---

## 💡 Key Learnings

* **Feature Reusability:** Pre-trained CNNs act as powerful universal feature extractors, enabling high accuracy (`>91%`) even with ~3,000 training images.
* **Resolution Matters:** Increasing input resolution from `150×150` to `299×299` (Xception's native resolution) allowed the network to capture finer fabric and garment details.
* **Learning Rate Dynamics:** `0.001` provided the optimal balance between fast convergence and training stability compared to aggressive (`0.1`) or overly conservative (`0.0001`) rates.
* **Combating Overfitting:** Combining data augmentation with a `0.2` dropout rate and early stopping successfully bridged the gap between training and validation performance.

---

## 🚀 What's Next?

* [ ] **Fine-Tuning:** Unfreeze the top convolutional blocks of Xception and train with a very low learning rate (`1e-5`) to further boost accuracy.
* [ ] **Architecture Benchmarking:** Compare Xception against lighter/newer backbones like **MobileNetV2**, **ResNet50**, and **EfficientNetB0**.
* [ ] **Advanced Augmentation:** Integrate `Albumentations` for richer color, lighting, and cutout transformations.
* [ ] **Model Deployment:** Wrap the saved model in a **FastAPI** or **TensorFlow Lite** service and deploy it as a live web app.

---

<div align="center">

*Learning by experimenting, understanding by building.*  

</div>
