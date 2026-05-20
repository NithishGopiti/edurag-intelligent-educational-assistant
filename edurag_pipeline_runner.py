import subprocess

services = [
    ["python", "initialize_edurag_tables.py"],
    ["uvicorn", "edurag_api:app", "--host", "0.0.0.0", "--port", "8090"]
]

for service in services:
    subprocess.Popen(service)

input()
