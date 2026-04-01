# Демо по API Gateway

## Подготовка
1. Должен быть установлен и запущен minikube
2. Должны быть установлены: `helm`, `skaffold`, `k6`
3. Необходимо в отдельной сессии запустить: `minikube tunnel`

## API composition
1. Из директории `api-composition` выполним запуск: `skaffold run`
2. Проверим единичные запросы к методам бэкенда: `curl -s http://localhost/user/1 | jq .` и `curl -s http://localhost/order-history  | jq .`
3. Проверим вызов метода, который агрегирует ответы от нескольких сервисов: `curl -s http://localhost/composition/1 | jq .`
4. Выполним очистку: `skaffold delete`

## Установка Traefik (необходимо для запуска следующих примеров)
`helm repo add traefik https://traefik.github.io/charts` \
`helm repo update` \
`helm install traefik traefik/traefik`

## Basic authentication
1. Из директории `basic-auth` выполним запуск: `skaffold run`
2. Попробуем выполнить запрос без указания логина / пароля: `curl http://localhost/hello`, должна вернуться ошибка 401 Unauthorized
3. Укажем логин / пароль: `curl -u "user1:pass1" http://localhost/hello`
4. Выполним очистку: `skaffold delete`

## Forward authentication
1. Из директории `forward-auth` выполним запуск: `skaffold run`
2. Запустим postman и импортируем коллекцию из файла `Auth forward.postman_collection.json`
3. Попробуем выполнить запрос `http://localhost/api/hello`, должна вернуться ошибка 401 Unauthorized
4. Выполним запрос `http://localhost/login` с указанием логина / пароля, в ответе должна вернуться кука `session_id`
5. Выполним запрос `http://localhost/auth` (данный запрос gateway будет посылать для валидации `session_id` при доступе к методам `/api/*`), в ответе должны вернуться заголовки `X-Auth-*`
6. Выполним запрос `http://localhost/api/hello`, в ответе должен вернуться json с информацией о пользователе
7. Выполним очистку: `skaffold delete`

## Circuit breaker
1. Из директории `circuit-breaker` выполним запуск: `skaffold run`
2. Запустим нагрузочный тест `k6 run load-test.js`, в отчете кол-во неуспешных запросов (http_req_failed) должно быть порядка 5% (см. `FAIL_RATE` в `backend/k8s/deployment.yaml`)
3. Поставим `FAIL_RATE` равным `0.35` в `backend/k8s/deployment.yaml` и перезапустим сервис: `skaffold run`
4. Запустим нагрузочный тест `k6 run load-test.js`, должен сработать circuit breaker, и в отчете кол-во неуспешных запросов (http_req_failed) будет близко к 100%
5. Выполним очистку: `skaffold delete`

## Очистка
1. Удалим Traefik: `helm uninstall traefik`
2. Через `minikube ssh` удалим образы: `docker rmi -f $(docker images -q --filter=reference='backend')`