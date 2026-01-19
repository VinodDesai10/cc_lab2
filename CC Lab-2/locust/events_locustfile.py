from locust import HttpUser, task, between
import random

class EventsUser(HttpUser):
    wait_time = between(1, 2)

    def on_start(self):
        self.user = f"user_{random.randint(1, 1000)}"

    @task(3)
    def view_events(self):
        with self.client.get(
            f"/events?user={self.user}",
            name="/events",
            catch_response=True
        ) as response:
            if response.status_code != 200:
                response.failure(f"Status {response.status_code}")