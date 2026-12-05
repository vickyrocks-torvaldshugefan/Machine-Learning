
import json
import base64
import io

import numpy as np
from PIL import Image
from tflite_runtime.interpreter import Interpreter

MODEL_PATH = "mobilenet_v1_1.0_224.tflite"

# Load model
interpreter = Interpreter(model_path=MODEL_PATH)
interpreter.allocate_tensors()

input_details = interpreter.get_input_details()
output_details = interpreter.get_output_details()


# Load ImageNet labels
with open("labels.txt", "r", encoding="utf-8") as f:
    labels = [line.strip() for line in f.readlines()]


def lambda_handler(event, context):
    try:
        # Decode image
        image_data = base64.b64decode(event["image_base64"])
        img = Image.open(io.BytesIO(image_data)).convert("RGB")
        img = img.resize((224, 224), Image.Resampling.BILINEAR)

        # Preprocess image
        x = np.array(img, dtype=np.float32)
        x = (x / 127.5) - 1.0
        x = np.expand_dims(x, axis=0)

        # Run inference
        interpreter.set_tensor(
            input_details[0]["index"], x
        )
        interpreter.invoke()

        predictions = interpreter.get_tensor(
            output_details[0]["index"]
        )[0]

        # Get top 5 predictions
        top_indices = np.argsort(predictions)[-5:][::-1]

        top_predictions = []

        for index in top_indices:
            top_predictions.append({
                "class_index": int(index),
                "label": labels[index],
                "score": float(predictions[index])
            })

        return {
            "statusCode": 200,
            "body": json.dumps({
                "top_5_predictions": top_predictions
            })
        }

    except Exception as e:
        return {
            "statusCode": 400,
            "body": json.dumps({"error": str(e)})
        }
