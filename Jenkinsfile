pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Install Dependencies') {
            steps {
                sh '''
                    python3 -m pip install -r requirements.txt
                    python3 -m pip install pytest
                '''
            }
        }

        stage('Run Tests') {
            steps {
                sh 'PYTHONPATH=. python3 -m pytest -v'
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
