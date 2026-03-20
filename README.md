# Запуск

```sh
docker compose -f .\1-mlflow\docker-compose.yaml --env-file .\1-mlflow\.env up -d --build
docker compose -f .\2-airflow\docker-compose.yaml --env-file .\2-airflow\.env up -d
docker compose -f .\3-lakefs\docker-compose.yaml --env-file .\3-lakefs\.env up -d
docker compose -f .\4-jupyterhub\docker-compose.yaml --env-file .\4-jupyterhub\.env up -d --build
docker compose -f .\5-ml-service\docker-compose.yaml --env-file .\5-ml-service\.env up -d --build
docker compose -f .\6-monitoring\docker-compose.yaml up -d
```


# Скриншоты с результатами выполнения
![alt text](screenshots/1.png)
![alt text](screenshots/2.png)
![alt text](screenshots/3.png)
![alt text](screenshots/4.png)
![alt text](screenshots/5.png)