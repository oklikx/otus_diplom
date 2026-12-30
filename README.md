# Автоматизация тестирования интернет-магазина Automation Exercise на Python

Дипломный проект OTUS. Набор проверяет [веб-интерфейс](https://automationexercise.com/) и [API](https://automationexercise.com/api_list) учебного магазина. Сценарии используют публичный каталог и временную корзину гостя. Регистрация и оформление заказов не требуются.

| Набор | Сценарии | Количество |
| --- | --- | ---: |
| [API](API_SCENARIOS.md) | Каталог, бренды, поиск и обработка ошибок | 22 |
| [UI](UI_SCENARIOS.md) | Карточки товаров, поиск, категории и корзина | 10 |

## Установка в Windows PowerShell

Проверено с Python 3.14.6. Выполняйте команды из корня репозитория. Для установки пакетов и доступа к магазину нужен интернет.

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pytest --collect-only -q
```

При сборе pytest должен обнаружить 32 теста. Для запуска API достаточно окружения Python. Для локального UI нужен Chrome и совместимый драйвер, который Selenium Manager может загрузить при первом запуске.

## Запуск

Выберите одну команду. Каждая записывает результаты Allure в отдельную папку.

```powershell
.\.venv\Scripts\python.exe -m pytest src/tests/api --alluredir=allure-results/api
.\.venv\Scripts\python.exe -m pytest src/tests/ui --headless --alluredir=allure-results/ui
.\.venv\Scripts\python.exe -m pytest --headless --alluredir=allure-results/full
```

Для повторного прогона укажите новую папку, чтобы отчёт содержал только результаты этого запуска. Уберите `--headless`, чтобы видеть окно браузера.

## Docker Compose и Selenoid

Нужны Docker Desktop в режиме Linux-контейнеров и свободные порты 4444 и 8081. Все команды выполняются из корня проекта в PowerShell. Остановите отдельно запущенный контейнер otus-chrome, если он занимает порт 4444.

```powershell
docker compose --profile tests build
docker compose up -d --wait selenoid selenoid-ui
```

[Интерфейс Selenoid](http://127.0.0.1:8081/) показывает сессии и очередь. [Статус](http://127.0.0.1:4444/status) содержит версии браузеров. Сервис работает в режиме драйверов с флагом -disable-docker. Chrome 128 и Firefox 125 запускаются внутри одного контейнера без доступа к Docker-сокету. Для этого режима используется [drivers.json](config/drivers.json). VNC и видеозапись не предусмотрены. Порты открыты только на localhost. Используйте эти версии браузеров только для учебного стенда.

### Параллельный прогон

По умолчанию используется один процесс, чтобы снизить нагрузку на публичный сайт. Для параллельной проверки ниже заданы два процесса pytest-xdist. Это лимит одновременных сессий Selenoid. При сообщении «queue full» остановите повторные запуски и дождитесь восстановления сайта. Под каждый запуск используйте отдельную папку результатов. Сервис tests монтирует только allure-results. После изменения исходников повторите сборку образа командой `docker compose --profile tests build tests`.

```powershell
$env:THREADS = '2'
$env:BROWSER = 'chrome'
$env:TEST_PATH = 'src/tests'
$env:RUN_ID = 'chrome-' + (Get-Date -Format yyyyMMdd-HHmmss)
docker compose run --rm tests
```

Повторите только UI-сценарии в Firefox. API от браузера не зависит.

```powershell
$env:BROWSER = 'firefox'
$env:TEST_PATH = 'src/tests/ui'
$env:RUN_ID = 'firefox-' + (Get-Date -Format yyyyMMdd-HHmmss)
docker compose run --rm tests
```

Переменные действуют в текущей сессии PowerShell. Для отчёта последнего запуска и остановки стенда выполните следующие команды. После просмотра отчёта остановите локальный сервер Allure сочетанием Ctrl+C.

```powershell
docker compose down
npx.cmd --yes allure@3.34.1 generate "allure-results/$env:RUN_ID" --output "allure-report/$env:RUN_ID" --open
```


## Проверенный запуск с Chrome 128 в Docker

В локальном Chrome 159 наблюдались сбросы соединения с сайтом. Полный набор прошёл в Chrome 128 через Remote WebDriver. Для воспроизведения запустите Docker Desktop в режиме Linux-контейнеров. Порт 4444 на компьютере должен быть свободен.

```powershell
docker run --rm -d --name otus-chrome --shm-size=1g -p 127.0.0.1:4444:4444 selenoid/chrome:128.0
```

Дождитесь готовности драйвера по адресу [localhost:4444/status](http://127.0.0.1:4444/status). Затем выполните команды ниже.

```powershell
try {
    .\.venv\Scripts\python.exe -m pytest --headless --executor=selenoid --selenoid-url=http://127.0.0.1:4444 --alluredir=allure-results/docker
} finally {
    docker stop otus-chrome
}
```

Здесь параметр `--executor=selenoid` включает удалённый драйвер. Подключение идёт напрямую к контейнеру Chrome. Для отдельного сервера Selenoid предусмотрены адрес с путём `/wd/hub` и [конфигурация браузера](config/browsers.json). Инструкция по локальному Jenkins приведена ниже.

## Отчёт Allure

Плагин allure-pytest сохраняет шаги, JSON-ответы API и скриншоты ошибок UI. Для просмотра результатов Docker-прогона установите Node.js 22.18 или новее с npm и выполните команду ниже. Для другого запуска замените путь к результатам.

```powershell
npx.cmd --yes allure@3.34.1 generate allure-results/docker --output allure-report/docker --open
```

## Структура

- [src/conftest.py](src/conftest.py) — параметры запуска, фикстуры и скриншоты.
- [src/pom](src/pom) — страницы, компоненты и локаторы Selenium.
- [src/helpers/api_client.py](src/helpers/api_client.py) — HTTP-клиент на Requests.
- [src/tests](src/tests) — наборы UI и API.
- [План архитектуры](ARCHITECTURE.md) описывает также запланированные элементы инфраструктуры.

## Локальный Jenkins

Из корня проекта в PowerShell выполните команды ниже. Понадобится Docker Desktop. Профиль ci использует отдельный том jenkins_home для настроек и истории. Не используйте docker compose down -v, если хотите сохранить данные.

```powershell
docker compose --profile ci up -d --build jenkins selenoid-ui
```

Откройте [Jenkins](http://127.0.0.1:8082/) и войдите под именем `otus`. При первой инициализации создаётся случайный пароль. Посмотреть его можно локально в терминале проекта. Не отправляйте его в чат и не сохраняйте в репозитории.

```powershell
docker compose exec -T jenkins cat /var/jenkins_home/secrets/otus-initial-password
```

После входа смените пароль в настройках пользователя. Файл содержит только первоначальное значение. Порт Jenkins опубликован на 127.0.0.1. Стенд предназначен для доверенного локального кода. Задание выполняется внутри контейнера Jenkins без подключения Docker-сокета.

### Запуск и результаты

При первом старте Jenkins создаёт [задание otus-diplom](http://127.0.0.1:8082/job/otus-diplom/) и ставит в очередь полный прогон. Для ручного запуска выберите **Build with Parameters**.

| Параметр | Значения | По умолчанию |
|---|---|---|
| SUITE | all — все 32, ui — 10, api — 22 | all |
| BROWSER | chrome или firefox, используется только для UI | chrome |
| THREADS | 1 или 2 процесса pytest-xdist | 1 |

В карточке сборки **Test Result** показывает результаты JUnit. Из **Build Artifacts** скачайте `allure-report/index.html` и откройте файл локально. Это автономный отчёт Allure со встроенными вложениями. Также доступны junit.xml и журналы UI при их наличии. Хранятся последние 20 сборок.

- При каждой сборке исходники src и pytest.ini копируются из локальной папки в чистый рабочий каталог Jenkins. Для изменений тестов выберите новую сборку вручную.
- После изменений Jenkinsfile выполните `docker compose restart jenkins`. При запуске Jenkins сравнит Pipeline с сохранённой версией и автоматически запустит изменённый сценарий.
- При изменении requirements.txt заново выполните команду запуска с --build.
- Остановить Jenkins можно командой `docker compose stop jenkins`. GitHub и вебхуки пока не подключены.

## Проверка Python-кода

Для разработки установите зависимости из requirements-dev.txt. Ruff проверяет
импорты, оформление docstring и ограничение в 79 символов для строк Python.
В PowerShell из корня проекта выполните следующие команды.

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
.\.venv\Scripts\ruff.exe check src
.\.venv\Scripts\ruff.exe format --check src
```

Для автоматического форматирования выполните `ruff format src` в активном
окружении. Длинные строковые литералы иногда требуют ручного переноса.
