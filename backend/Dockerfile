FROM python:3.11-slim

WORKDIR /app

# copy requirements and install (cache layer)
COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

# copy the app code
COPY . /app

# default command to run the FastAPI server
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]
