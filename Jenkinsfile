pipeline {
    agent any
    environment {
        IMAGE_NAME = 'campuspulse'
    }
    stages {
        stage('Checkout') {
            steps { checkout scm }
        }
        stage('Install dependencies') {
            steps {
                sh 'python3 -m venv .venv'
                sh '. .venv/bin/activate && pip install -r requirements.txt'
            }
        }
        stage('Run tests') {
            steps {
                sh '. .venv/bin/activate && pytest -v'
            }
        }
        stage('Build Docker image') {
            steps {
                sh 'docker build -t ${IMAGE_NAME}:${BUILD_NUMBER} .'
            }
        }
        stage('Deployment readiness') {
            steps {
                sh 'echo "Tests passed. Docker image built. Ready for controlled deployment."'
            }
        }
    }
    post {
        success { echo 'CampusPulse CI pipeline completed successfully.' }
        failure { echo 'Pipeline failed. Review test/build logs before deployment.' }
        always { echo 'Pipeline execution finished.' }
    }
}
