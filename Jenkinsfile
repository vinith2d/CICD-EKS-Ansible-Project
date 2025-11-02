pipeline {
    agent any

    environment {
        DOCKER_IMAGE = "flask-eks-app"
        DOCKERHUB_USER = "vinith21"
    }

    stages {
        stage('Checkout') {
            steps {
                git 'https://github.com/vinith2d/CICD-EKS-Ansible.git'
            }
        }

        stage('Build Docker Image') {
            steps {
                sh 'docker build -t $DOCKERHUB_USER/$DOCKER_IMAGE:latest .'
            }
        }

        stage('Push to DockerHub') {
            steps {
                withCredentials([string(credentialsId: 'dockerhub-pass', variable: 'DOCKER_PASS')]) {
                    sh 'echo $DOCKER_PASS | docker login -u $DOCKERHUB_USER --password-stdin'
                    sh 'docker push $DOCKERHUB_USER/$DOCKER_IMAGE:latest'
                }
            }
        }

        stage('Deploy with Ansible') {
            steps {
                dir('ansible') {
                    sh 'ansible-playbook -i inventory.ini playbook.yml'
                }
            }
        }

        stage('Kubernetes Deployment on EKS') {
            steps {
                dir('k8s') {
                    sh '''
                    aws eks update-kubeconfig --region us-east-1 --name flask-cluster
                    kubectl apply -f namespace.yaml
                    kubectl apply -f deployment.yaml
                    kubectl apply -f service.yaml
                    '''
                }
            }
        }
    }
}
