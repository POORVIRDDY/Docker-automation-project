FROM python:3.12-alpine

WORKDIR /app
RUN mkdir -p /home/data/output

COPY IF.txt /home/data/IF.txt
COPY AlwaysRememberUsThisWay.txt /home/data/AlwaysRememberUsThisWay.txt
COPY scripts.py /app/scripts.py

CMD ["python", "/app/scripts.py"]

