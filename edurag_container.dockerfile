FROM python:3.11

WORKDIR /edurag_platform

COPY . .

RUN pip install -r edurag_requirements.txt

CMD ["python", "edurag_pipeline_runner.py"]
