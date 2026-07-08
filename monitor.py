import requests
import time

urls = [
    "https://www.google.com",
    "http://example.com",
    "https://www.github.com"
]

for url in urls:

    if url.startswith("https://"):
        security = "Secure (HTTPS)"
    else:
        security = "Insecure (HTTP)"

    start_time = time.time()

    response = requests.get(url)

    end_time = time.time()

    response_time = end_time - start_time

    print(f"URL: {url}")
    print(f"Security: {security}")
    print(f"Status Code: {response.status_code}")
    print(f"Response Time: {response_time:.2f} seconds")
    print("-" * 40)