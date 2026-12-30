pipeline {
    agent any
    options {
        disableConcurrentBuilds()
        skipDefaultCheckout()
        buildDiscarder(logRotator(numToKeepStr: '20'))
        timeout(time: 20, unit: 'MINUTES')
    }
    parameters {
        choice(name: 'SUITE', choices: ['all', 'ui', 'api'], description: 'Набор тестов')
        choice(name: 'BROWSER', choices: ['chrome', 'firefox'], description: 'Браузер для UI')
        choice(name: 'THREADS', choices: ['1', '2'], description: 'Число процессов pytest')
    }
    stages {
        stage('Подготовка') {
            steps {
                deleteDir()
                sh '''
                    cp -R /project/src .
                    cp /project/pytest.ini .
                    python --version
                    python -m pip check
                '''
            }
        }
        stage('Pytest') {
            steps {
                sh '''
                    # В первой сборке Jenkins ещё может не экспортировать параметры.
                    SUITE=${SUITE:-all}
                    BROWSER=${BROWSER:-chrome}
                    THREADS=${THREADS:-1}
                    case "$SUITE" in
                        all) target=src/tests ;;
                        ui|api) target=src/tests/$SUITE ;;
                        *) exit 2 ;;
                    esac
                    python -m pytest "$target" -n "$THREADS" --headless \
                        --executor=selenoid --selenoid-url=http://selenoid:4444/wd/hub \
                        --browser="$BROWSER" --junitxml=junit.xml
                '''
            }
            post {
                always {
                    script {
                        if (fileExists('junit.xml')) {
                            junit 'junit.xml'
                        }
                        if (fileExists('allure-results')) {
                            writeFile file: 'allure.json', text: '{"name":"OTUS · Automation Exercise","plugins":{"awesome":{"options":{"singleFile":true}}}}'
                            sh 'allure generate allure-results -c allure.json -o allure-report'
                            archiveArtifacts artifacts: 'allure-report/index.html, junit.xml, automation_*.log'
                        }
                    }
                }
            }
        }
    }
}
