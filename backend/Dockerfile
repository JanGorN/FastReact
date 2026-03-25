FROM python:3.11-slim
WORKDIR /app

RUN apt-get update && apt-get install -y --no-install-recommends \
	build-essential \
	gcc \
	libffi-dev \
	libssl-dev \
	ca-certificates \
	&& rm -rf /var/lib/apt/lists/*

COPY requirements.txt /app/requirements.txt

RUN python -m pip install --upgrade pip setuptools wheel && \
	pip install --no-cache-dir -r /app/requirements.txt

COPY . /app
EXPOSE 8484
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8484"]
