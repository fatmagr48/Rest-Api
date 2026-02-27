pipeline {
    agent any

    stages {

        stage('Checkout') {
            steps {
                echo 'Checking out code...'
                checkout scm
            }
        }

        stage('Build Docker Image') {
            steps {
                sh 'docker build -t rest-api-app .'
            }
        }

        stage('Run Container') {
            steps {
                sh 'docker stop rest-api || true'
                sh 'docker rm rest-api || true'
                sh 'docker run -d -p 8000:8000 --name rest-api rest-api-app'
            }
        }

        stage('Health Check') {
            steps {
                sh 'sleep 5'
                sh 'curl http://localhost:8000/api/health/'
            }
        }
    }
}