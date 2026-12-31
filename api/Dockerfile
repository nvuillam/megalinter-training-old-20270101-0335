FROM python:3.14
RUN apt-get update && apt-get install -y --no-install-recommends curl
COPY . /app
WORKDIR /app
RUN pip install -r requirements.txt && useradd --create-home --uid 10001 patchwork
USER 10001
ENTRYPOINT ["python", "-m", "patchwork.app"]
