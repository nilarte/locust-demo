from locust import HttpUser, task, between


class DemoUser(HttpUser):
    wait_time = between(1, 1)  # each user waits 1s between requests

    @task
    def hello(self):
        self.client.get("/hello")
