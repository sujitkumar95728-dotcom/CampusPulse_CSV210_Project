# Quick command sheet

```bash
# Check tools
git --version
docker --version
docker compose version
python3 --version

# Run app + monitoring
docker compose up --build -d
docker compose ps
docker compose logs -f campuspulse

# Verify
curl http://localhost:5000/health
curl http://localhost:5000/api/issues
curl http://localhost:5000/metrics

# Test
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pytest -v

# Risk demo
python scripts/deployment_risk.py --test-failures 0 --error-rate 0.01 --cpu 40
python scripts/deployment_risk.py --test-failures 1 --error-rate 0.08 --cpu 95

# Git history (make meaningful commits)
git init
git add .
git commit -m "Create CampusPulse Flask issue tracker"
git add Dockerfile docker-compose.yml prometheus.yml
git commit -m "Containerize app and configure Prometheus"
git add Jenkinsfile tests scripts
git commit -m "Add CI pipeline tests and deployment risk assessment"
git branch -M main
git remote add origin <YOUR_GITHUB_REPOSITORY_URL>
git push -u origin main
```
