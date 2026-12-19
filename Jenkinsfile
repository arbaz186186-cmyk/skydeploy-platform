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

        stage('Security Scan') {
            steps {
                sh '''
                    docker run --rm \
                      -v /var/run/docker.sock:/var/run/docker.sock \
                      aquasec/trivy:latest image \
                      --ignore-unfixed \
                      --exit-code 1 \
                      --severity HIGH,CRITICAL \
                      skydeploy-app:latest
                '''
            }
        }

        stage('Push to Docker Hub') {
            steps {
                withCredentials([usernamePassword(
                    credentialsId: 'dockerhub-creds',
                    usernameVariable: 'DOCKERHUB_USERNAME',
                    passwordVariable: 'DOCKERHUB_PASSWORD'
                )]) {
                    sh '''
                        set -e
                        trap 'docker logout >/dev/null 2>&1 || true' EXIT

                        echo "$DOCKERHUB_PASSWORD" | docker login \
                          -u "$DOCKERHUB_USERNAME" \
                          --password-stdin

                        docker tag skydeploy-app:latest \
                          "$DOCKERHUB_USERNAME/skydeploy-app:latest"

                        docker push "$DOCKERHUB_USERNAME/skydeploy-app:latest"
                    '''
                }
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
