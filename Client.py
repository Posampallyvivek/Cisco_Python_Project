import socket

import pandas as pd
import requests

response = requests.get("http://127.0.0.1:8000/countries", timeout=10)
response.raise_for_status()

df = pd.DataFrame(
    response.json(), columns=["name", "capital", "population", "area"]
)
data = df.to_csv(index=False).encode("utf-8")

if len(data) > 65507:
    raise ValueError("CSV is too large for a single UDP message")

with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as client:
    client.settimeout(10)
    client.sendto(data, ("127.0.0.1", 8000))
    reply, _ = client.recvfrom(1024)
    print(reply.decode("utf-8"))