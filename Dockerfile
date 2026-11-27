FROM python:3.12-slim
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 MPLBACKEND=Agg
# compilers/interpreters used by the polyglot runner (optional but small)
RUN apt-get update && apt-get install -y --no-install-recommends gcc g++ libc6-dev nodejs perl gawk bc default-jdk-headless libgl1 libglib2.0-0 \
    && rm -rf /var/lib/apt/lists/*
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
RUN useradd -m app && chown -R app /app
USER app
# default: data contract -> tests -> train; override with e.g. `docker run industry-ml python polyglot_run_all.py`
CMD ["sh", "-c", "python industry_ml.py quality && python -m unittest discover -s . -p 'test_*.py' && python industry_ml.py train"]
