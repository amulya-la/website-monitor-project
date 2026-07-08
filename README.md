# Website Monitor Project

## Overview
A Python application that checks the availability of websites by sending HTTP GET requests. It displays the HTTP status code, response time, and identifies whether a URL is secure (HTTPS) or insecure (HTTP).

## Features
- Checks multiple website URLs
- Displays HTTP status codes
- Measures response time
- Detects insecure HTTP URLs
- Automated testing using pytest and mocked API responses

## Technologies Used
- Python
- requests
- pytest
- Git
- GitHub

## How to Run

1. Install dependencies

```bash
pip install -r requirements.txt
```

2. Run the project

```bash
python monitor.py
```

3. Run tests

```bash
pytest
```

## Project Structure

```
website-monitor-project/
│
├── monitor.py
├── test_monitor.py
├── requirements.txt
├── README.md
└── .gitignore
```