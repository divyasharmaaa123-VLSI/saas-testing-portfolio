# SaaS API Testing Framework

Automated SaaS API testing framework built using Python, Pytest, Docker, and GitHub Actions.

## Features
- REST API testing
- Authentication validation
- Regression testing
- HTML test reports
- Dockerized execution
- CI/CD ready

## Tech Stack
- Python
- Pytest
- Requests
- Docker
- GitHub

## Run Locally
pip install -r requirements.txt
python -m pytest tests/ -v

## Run Using Docker
docker build -t saas-testing-portfolio .
docker run saas-testing-portfolio
