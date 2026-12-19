pipeline {
    agent any

    options {
        skipDefaultCheckout(true)
        timestamps()
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Setup Python Environment') {
            steps {
                sh '''
                    python3 -m venv .venv
                    .venv/bin/python -m pip install --upgrade pip
                    .venv/bin/python -m pip install -r requirements.txt
                    .venv/bin/python -m pip install pytest
                '''
            }
        }

        stage('Run Tests') {
            steps {
                sh 'PYTHONPATH=. .venv/bin/python -m pytest -v'
            }
        }

        stage('Build Docker Image') {
            steps {
                sh 'docker build -t skydeploy-app:latest .'
            }
        }
    }

    post {
        success {
            echo 'SKYDEPLOY CI Pipeline Successful!'
        }
        failure {
            echo 'SKYDEPLOY CI Pipeline Failed!'
        }
    }
}
