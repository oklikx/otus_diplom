FROM python:3.14-slim AS python
WORKDIR /opt/otus
COPY requirements.txt .
RUN python -m venv /opt/venv && /opt/venv/bin/pip install --no-cache-dir -r requirements.txt

FROM node:24-trixie-slim AS reports
RUN npm install --prefix /opt/reports --no-audit --no-fund allure@3.34.1

FROM jenkins/jenkins:lts-jdk21
RUN jenkins-plugin-cli --plugins workflow-aggregator junit
COPY --from=python /usr/local/ /usr/local/
COPY --from=python /opt/venv/ /opt/venv/
COPY --from=reports /usr/local/bin/node /usr/local/bin/node
COPY --from=reports /opt/reports/ /opt/reports/
ENV PATH="/opt/venv/bin:/opt/reports/node_modules/.bin:${PATH}"
RUN python -c "import pytest, selenium, requests, ssl, sqlite3" && allure --version
COPY config/jenkins/init.groovy /usr/share/jenkins/ref/init.groovy.d/otus.groovy
