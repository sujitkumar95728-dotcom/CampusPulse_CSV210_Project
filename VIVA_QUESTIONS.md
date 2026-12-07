# CSV210 CampusPulse — Viva Preparation

Answer in your own words and be ready to show the relevant file or command.

1. **What problem does CampusPulse solve?**  
   It provides a central way to report campus issues and track their status.

2. **What is DevOps?**  
   A culture and set of practices that bring development and operations together to deliver software reliably and frequently.

3. **What is CI?**  
   Continuous Integration: frequently integrating code changes and automatically building/testing them.

4. **What is CD?**  
   Continuous Delivery/Deployment: automating the process of preparing or releasing tested software.

5. **What is Git?**  
   A distributed version-control system that tracks changes.

6. **What is GitHub?**  
   A hosting and collaboration platform for Git repositories.

7. **What is Docker?**  
   A platform for packaging and running applications in containers.

8. **Image vs container?**  
   An image is the packaged template; a container is a running instance of that image.

9. **What does the Dockerfile do?**  
   Defines how the application image is built.

10. **What does Docker Compose do?**  
    Defines and runs multiple related services, here the app and Prometheus.

11. **What is Jenkins?**  
    An automation server used here to run the CI pipeline.

12. **What is a Jenkinsfile?**  
    A text file defining a Jenkins pipeline as code.

13. **Explain this pipeline.**  
    Checkout source, install dependencies, run pytest, build a versioned Docker image and report the result.

14. **What is Prometheus?**  
    A monitoring system that collects and stores time-series metrics.

15. **What is `/metrics`?**  
    An endpoint exposing application metrics in Prometheus format.

16. **What is `/health`?**  
    A health-check endpoint that checks whether the application can query its database.

17. **Why SQLite?**  
    It is lightweight and requires no separate database server for this prototype.

18. **Why use parameterized SQL?**  
    It separates values from SQL commands and helps prevent SQL injection.

19. **What is pytest?**  
    A Python testing framework used to automate functional checks.

20. **What happens if required form fields are missing?**  
    The API returns HTTP 400 with a validation message.

21. **What is HTTP 201?**  
    It indicates that a resource was successfully created.

22. **What is HTTP 503?**  
    It indicates that the service is unavailable or unhealthy.

23. **What is monitoring vs logging?**  
    Monitoring tracks metrics and system condition; logging records individual events and messages.

24. **What is the deployment-risk script?**  
    A rule-based Python script that scores test failures, error rate and CPU usage to recommend deploy, caution or block.

25. **Is the risk script a trained AI model?**  
    No. It is an explainable rule-based prototype, not machine learning.

26. **Does this project perform automatic rollback?**  
    No. It provides a risk recommendation. Automatic rollback needs a deployment target, health verification and a tested previous version.

27. **What is the CAMS framework?**  
    Culture, Automation, Measurement and Sharing.

28. **What is SDLC?**  
    Software Development Life Cycle: planning, analysis, design, implementation, testing, deployment and maintenance.

29. **How do you troubleshoot a failed container?**  
    Check `docker compose ps`, inspect `docker compose logs campuspulse`, verify ports and configuration, then retest health.

30. **What did you personally contribute?**  
    Explain truthfully the code you wrote or changed, commands you executed, tests you ran and decisions you made. Never claim work you did not perform.
