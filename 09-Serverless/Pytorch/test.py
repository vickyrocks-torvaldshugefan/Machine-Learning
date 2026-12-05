import base64
import requests

url = "http://localhost:8080/2015-03-31/functions/function/invocations"

img_url = "http://bit.ly/mlbookcamp-pants"

response = requests.get(img_url)
response.raise_for_status()

img_bytes = response.content
img_b64 = base64.b64encode(img_bytes).decode("utf-8")

result = requests.post(
    url,
    json={"image_base64": img_b64}
).json()

print(result)

print("Status:", response.status_code)
print("Content-Type:", response.headers.get("Content-Type"))
print("Image size:", len(img_bytes))