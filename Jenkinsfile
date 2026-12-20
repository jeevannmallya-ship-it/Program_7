
pipeline {
    agent any

    stages {

        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Build') {
            steps {
                echo 'Building Java Calculator Application'
                bat 'javac Calculator.java'
            }
        }

        stage('Test') {
            steps {
                echo 'Executing Calculator Tests'
                bat 'java Calculator'
            }
        }

        stage('Run Application') {
            steps {
                echo 'Running Calculator Application'
                bat 'java Calculator'
            }
        }
    }

    post {
        success {
            echo 'CI Pipeline completed Successfully'
        }

        failure {
            echo 'CI Pipeline failed'
        }
    }
}
