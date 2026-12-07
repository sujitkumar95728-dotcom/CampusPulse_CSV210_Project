# CampusPulse — CSV210 DevOps Project

**Technology combination:** Git/GitHub + Docker + Jenkins + Prometheus + deployment-risk script.

CampusPulse is a campus issue reporting and tracking web application. Students can submit issues; users can view reports and update their status. The project demonstrates a containerized application, automated tests, a Jenkins CI pipeline, Prometheus metrics and an explainable deployment-risk scoring script.

## 1. Requirements
- macOS/Linux/Windows with Docker Desktop or Docker Engine + Compose
- Python 3.10+ (for local testing)
- Git
- Jenkins with Pipeline, Git and Docker access (for CI demonstration)

## 2. Run with Docker
```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd CampusPulse_CSV210
docker compose up --build -d
docker compose ps
```
Open:
- Application: http://localhost:5000
- Health check: http://localhost:5000/health
- Prometheus: http://localhost:9090
- Metrics: http://localhost:5000/metrics

Stop:
```bash
docker compose down
```
Keep database data while stopping. To delete the demo database too:
```bash
docker compose down -v
```

## 3. Run locally and test
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pytest -v
python -c "from app import init_db; init_db()"
python app.py
```

## 4. API examples
Create:
```bash
curl -X POST http://localhost:5000/api/issues \
-H "Content-Type: application/json" \
-d '{"student":"Asha","location":"Library","description":"Dustbin is full"}'
```
List:
```bash
curl http://localhost:5000/api/issues
```
Update status (replace 1 with returned ID):
```bash
curl -X PATCH http://localhost:5000/api/issues/1 \
-H "Content-Type: application/json" -d '{"status":"Resolved"}'
```

## 5. Jenkins
1. Push this repository to GitHub.
2. Configure a Jenkins Pipeline job using **Pipeline script from SCM**.
3. Set SCM to Git and enter your repository URL and branch.
4. Ensure the Jenkins agent has Python, Docker CLI and Docker daemon access.
5. Run **Build Now** and inspect Checkout, Install dependencies, Run tests and Build Docker image stages.

The included Jenkinsfile builds a versioned image after tests pass. It intentionally does not deploy to a public server; configure a safe deployment target and credentials only with faculty approval.

## 6. Prometheus
Prometheus scrapes `campuspulse:5000/metrics` every 15 seconds. In Prometheus UI, try:
- `campuspulse_http_requests_total`
- `rate(campuspulse_http_requests_total[1m])`
- `campuspulse_request_duration_seconds_count`

Generate activity by opening the app and submitting test reports.

## 7. Deployment risk script
```bash
python scripts/deployment_risk.py --test-failures 0 --error-rate 0.01 --cpu 40
python scripts/deployment_risk.py --test-failures 1 --error-rate 0.08 --cpu 95
```
This is a simple, explainable rule-based risk scoring enhancement, not machine learning or a claim of autonomous rollback. The output recommends whether to deploy cautiously or block deployment.

## 8. Test cases
| Test | Expected result |
|---|---|
| Health endpoint | HTTP 200, healthy |
| Submit valid issue | HTTP 201 |
| Submit missing field | HTTP 400 |
| List issues | HTTP 200, JSON array |
| Update to Resolved | HTTP 200 |
| Invalid status | HTTP 400 |
| Metrics endpoint | HTTP 200 with Prometheus metrics |

## 9. Evidence to capture
Take your own screenshots after running the project:
1. CampusPulse home page with a submitted issue.
2. `docker compose ps` showing app and Prometheus containers.
3. `/health` response.
4. `pytest -v` showing passing tests.
5. Jenkins pipeline stage view with successful stages.
6. Prometheus query result for request counter.
7. Risk script output for low-risk and high-risk inputs.
Do not use fabricated screenshots or claim a stage passed until you run it.

## 10. AI-tool disclosure
If ChatGPT was used to help draft, explain or debug code, disclose that assistance in the report and describe what you personally tested, changed and understood. You must be able to explain every submitted file.

## 11. Limitations and future work
- Demo authentication is not implemented.
- SQLite is suitable for this academic demonstration, not high-concurrency production use.
- Prometheus currently monitors application request metrics; host/container resource exporters can be added.
- Risk score uses transparent rules rather than a trained AI model.
- Future work: role-based access, image uploads, notifications, Grafana dashboards and deployment rollback after adding a verified deployment environment.
