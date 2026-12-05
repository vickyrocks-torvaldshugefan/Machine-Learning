FROM public.ecr.aws/lambda/python:3.10

COPY requirements.txt ./

RUN pip install numpy==1.23.5

RUN pip install https://github.com/alexeygrigorev/tflite-aws-lambda/raw/main/tflite/tflite_runtime-2.14.0-cp310-cp310-linux_x86_64.whl

RUN pip install -r requirements.txt

COPY app.py ./
COPY labels.txt ./
COPY mobilenet_v1_1.0_224.tflite ./

CMD ["app.lambda_handler"]