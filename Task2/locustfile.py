from locust import HttpUser, between, task

class WebsiteUser(HttpUser):
    # Интервал между запросами виртуального пользователя от 1 до 5 секунд
    wait_time = between(1, 5)
   
    @task
    def index(self):
        self.client.get("/")