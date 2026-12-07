# CSV210 Project Report
## CampusPulse: Containerized Campus Issue Tracker with CI, Monitoring and Deployment-Risk Assessment

**Course:** CSV210 — DevOps and AI Overview  
**Student:** [Your Name]  
**Registration Number:** [Your Registration Number]  
**Faculty:** [Faculty Name]  
**Date:** [Submission Date]

> Complete the placeholders and replace planned/evidence statements with your own actual results before submission.

## 1. Problem Statement and Objectives (4 marks)

### Problem
Campus maintenance issues such as overflowing dustbins, broken lights and water leakage may be reported informally. This can make tracking, prioritization and follow-up difficult.

### Proposed solution
CampusPulse is a web-based issue tracker. A user submits a report with their name, campus location and description. Reports are stored in SQLite and can be moved through Pending, In Progress and Resolved states.

### Objectives
1. Provide a simple form for submitting campus issues.
2. Store and display reports through a REST API.
3. Package the application in Docker for repeatable execution.
4. Run automated tests and Docker image builds through Jenkins.
5. Expose application metrics for Prometheus monitoring.
6. Demonstrate a transparent deployment-risk scoring enhancement.

### Scope
This academic prototype focuses on issue reporting, status tracking and DevOps automation. It does not claim production authentication, cloud deployment or automatic rollback.

## 2. Background and Methodology (4 marks)

### DevOps concepts
- **Version control:** Git records source-code history and GitHub hosts the repository.
- **Continuous Integration:** Jenkins checks out code, installs dependencies, runs tests and builds a Docker image.
- **Containerization:** Docker packages the application and dependencies into a consistent runtime.
- **Monitoring:** Prometheus periodically scrapes application metrics.
- **Risk assessment:** A Python rule-based script converts test failures, HTTP error rate and CPU usage into a deployment-risk score.

### Why these tools?
The selected tools directly match the course themes of Git/GitHub, Docker, Jenkins and Prometheus. They create a demonstrable workflow without requiring paid cloud infrastructure.

### Method
1. Identify the campus reporting problem.
2. Design a Flask application and SQLite data model.
3. Implement API endpoints and a browser interface.
4. Write automated tests.
5. Build and run the container using Docker Compose.
6. Configure Jenkins stages for checkout, test and image build.
7. Configure Prometheus scraping.
8. Run normal and failure-risk examples and record evidence.

## 3. Architecture / Workflow (3 marks)

```text
Student / Staff Browser
          |
          v
   CampusPulse UI
          |
          v
     Flask REST API --------> SQLite Database
          |
          +---- /health
          |
          +---- /metrics <--------- Prometheus
                                  (scrapes every 15 sec)

GitHub Repository
          |
          v
       Jenkins
          |
          +--> Install dependencies
          +--> Run pytest
          +--> Build Docker image
          +--> Report pipeline result

CI + Monitoring Signals
          |
          v
 Python Deployment-Risk Script
          |
          v
 Deploy / Caution / Block recommendation
```

### Components
- Flask: web server and REST API.
- SQLite: issue persistence.
- Docker: application container.
- Docker Compose: application and Prometheus orchestration.
- Jenkins: CI pipeline.
- Prometheus: metrics collection.
- Pytest: automated tests.
- Python risk script: explainable deployment recommendation.

## 4. Implementation Evidence (4 marks)

Include your own screenshots and explain each:
1. Application interface showing an issue.
2. Docker Compose container status.
3. Health endpoint response.
4. Automated test output.
5. Jenkins pipeline stage result.
6. Prometheus metrics query.
7. Deployment-risk script output.

### Important implementation files
- `app.py`: Flask routes, database operations and metrics.
- `tests/test_app.py`: automated functional and validation tests.
- `Dockerfile`: reproducible application image.
- `docker-compose.yml`: application and monitoring services.
- `Jenkinsfile`: CI stages.
- `prometheus.yml`: scrape configuration.
- `scripts/deployment_risk.py`: deployment-risk scoring.

## 5. Testing, Results and Conclusion (3 marks)

### Test plan
Run `pytest -v`. The suite checks health, issue creation, validation, status updates, invalid status handling and metrics exposure.

| Scenario | Expected result |
|---|---|
| Submit complete report | 201 Created |
| Submit incomplete report | 400 Bad Request |
| Update issue to Resolved | 200 OK |
| Use unsupported status | 400 Bad Request |
| Check application health | 200 OK |
| Read metrics | 200 OK |

### Results
Fill this table only after executing the tests:

| Verification | Actual result |
|---|---|
| Local test suite | [Pass/fail and count] |
| Docker application | [Observed result] |
| Jenkins pipeline | [Observed result] |
| Prometheus scrape | [Observed result] |
| Risk script | [Observed result] |

### Conclusion
CampusPulse demonstrates how a small web application can be integrated with DevOps practices. Docker provides repeatable packaging, Jenkins automates verification and image building, and Prometheus exposes operational metrics. The risk script demonstrates a basic decision-support enhancement. The project can be extended with authentication, alerting and a controlled deployment environment.

## 6. Formatting and References (2 marks)

### References
1. Flask documentation — https://flask.palletsprojects.com/
2. Docker documentation — https://docs.docker.com/
3. Jenkins Pipeline documentation — https://www.jenkins.io/doc/book/pipeline/
4. Prometheus documentation — https://prometheus.io/docs/
5. Pytest documentation — https://docs.pytest.org/

### AI assistance disclosure
ChatGPT was used as an assistance tool for project planning, code drafting and documentation structure. The student must state which parts were personally implemented, tested, modified and understood. All generated code must be reviewed and explained during viva.
