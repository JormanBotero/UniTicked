pipeline {
    agent any

    environment {
        IMAGE_NAME = "uniticket-grupo-6"
    }

    stages {

        stage('Checkout') {
            steps {
                checkout scm
                echo "Código descargado correctamente"
            }
        }

        stage('Build imagen') {
            steps {
                script {
                    sh "docker build --no-cache -t ${IMAGE_NAME}:latest ."
                }
            }
        }

        stage('Linting - flake8') {
            steps {
                sh """
                    docker run --rm ${IMAGE_NAME}:latest \
                        python3 -m flake8 . \
                        --exclude=venv,__pycache__,migrations,staticfiles \
                        --format=default
                """
            }
        }

        stage('SAST - Bandit') {
            steps {
                sh """
                    docker run --rm ${IMAGE_NAME}:latest \
                        python3 -m bandit -r . \
                        -ll \
                        --exclude ./venv,./migrations \
                        -f txt
                """
            }
        }

        stage('Unit Tests') {
            steps {
                withCredentials([file(credentialsId: 'CREDENTIALS', variable: 'DOTENV')]) {
                    sh '''
                        cp $DOTENV .env
                        docker compose -p uniticket-grupo-6-test down -v || true
                        docker compose -p uniticket-grupo-6-test run --rm web pytest -v
                    '''
                }
            }
        }

        stage('Deploy to Staging') {
            steps {
                withCredentials([file(credentialsId: 'CREDENTIALS', variable: 'DOTENV')]) {
                    sh '''
                        cp $DOTENV .env
                        docker compose -p uniticket-grupo-6 down -v
                        docker compose -p uniticket-grupo-6 up -d --build
                    '''
                }
            }
        }
    }

    post {
        success {
            echo '¡Pipeline Completo! El código es seguro para integrar.'
        }

        failure {
            echo 'Pipeline falló. Revisar los logs antes de reintentar el PR.'
        }
    }
}