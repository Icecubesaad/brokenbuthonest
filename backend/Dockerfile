FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt
COPY app ./app
COPY test_main.py ./test_main.py
ENV PORT=4400
EXPOSE 4400
CMD ["uvicorn","app.main:app","--host","0.0.0.0","--port","4400"]
