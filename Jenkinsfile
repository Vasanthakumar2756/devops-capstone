pipeline {
    agent any

    options {
        skipDefaultCheckout()
        disableConcurrentBuilds()
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Setup') {
            steps {
                sh '''
                    python3 -m venv .venv
                    .venv/bin/python -m pip install -r requirements.txt pytest
                '''
            }
        }

        stage('Test') {
            steps {
                sh '''
                    .venv/bin/python -m pytest -v test_app.py
                '''
            }
        }

        stage('Deploy') {
            steps {
                sh '''
                    set -eu

                    RUNTIME="$HOME/hello-capstone-5001"
                    export DATA_DIR="$RUNTIME/data"
                    mkdir -p "$DATA_DIR"

                    # Stop the previous application
                    if [ -s "$RUNTIME/app.pid" ]; then
                        PID=$(cat "$RUNTIME/app.pid")

                        case "$PID" in
                            ''|*[!0-9]*|0*|1) exit 1 ;;
                        esac

                        if kill -0 "$PID" 2>/dev/null; then
                            grep -Fzxq "CAPSTONE_JOB=$JOB_NAME" "/proc/$PID/environ"
                            kill "$PID"
                            sleep 2
                        fi

                        rm -f "$RUNTIME/app.pid"
                    fi

                    # Set environment variables
                    export JENKINS_NODE_COOKIE=dontKillMe
                    export CAPSTONE_JOB="$JOB_NAME"
                    export PATH="$PWD/.venv/bin:$PATH"
                    export FLASK_SKIP_DOTENV=1
                    unset GREETING

                    # Start Flask in the background
                    nohup flask --app app run --host 127.0.0.1 --port 5001 --no-reload > "$RUNTIME/app.log" 2>&1 < /dev/null &

                    echo $! > "$RUNTIME/app.pid"

                    sleep 3
                    kill -0 "$(cat "$RUNTIME/app.pid")"
                '''
            }
        }

        stage('Verify') {
            steps {
                sh '''
                    curl -fsS --retry 5 --retry-delay 2 --retry-connrefused http://localhost:5001/ > response.txt

                    cat response.txt

                    echo "$BUILD_NUMBER" > version.txt

                    cat version.txt
                '''

                archiveArtifacts artifacts: 'app.py,test_app.py,requirements.txt,Jenkinsfile,version.txt,response.txt',
                                 fingerprint: true
            }
        }
    }
}
