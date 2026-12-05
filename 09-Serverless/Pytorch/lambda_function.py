import base64
from io import BytesIO
from urllib import request
import numpy as np
import onnxruntime as ort
from PIL import Image

session = ort.InferenceSession(
    "clothing_classifier_mobilenet_v2_latest.onnx", providers=["CPUExecutionProvider"]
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
    img = img.resize(target_size, Image.NEAREST)
    return img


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
    result = session.run([output_name], {input_name: X})
    float_predictions = result[0][0].tolist()
    return dict(zip(classes, float_predictions))


def lambda_handler(event, context):
    if "image_base64" in event:
        img_bytes = base64.b64decode(event["image_base64"])
        img = Image.open(BytesIO(img_bytes))
    else:
        with request.urlopen(event["url"]) as resp:
            img = Image.open(BytesIO(resp.read()))
    return predict(img)
