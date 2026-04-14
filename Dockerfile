FROM python:3.11
WORKDIR /app
COPY requirements.txt .
RUN pip install requests
COPY day3.py .
CMD ["python", "day3.py"]

