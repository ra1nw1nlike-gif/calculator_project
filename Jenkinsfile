pipeline {
    agent any

    stages {

        stage('Build') {
            steps {
                bat 'echo Building project...'
            }
        }

        stage('Test') {
            steps {
                bat 'python -m unittest test_calculator.py'
            }
        }

        stage('Delivery') {
            steps {
                bat 'mkdir cargo'
                bat 'copy calculator.py cargo'
            }
        }
    }
}