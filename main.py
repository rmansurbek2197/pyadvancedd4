import random
import time

class Backoff:
    def __init__(self, max_attempts, initial_delay, max_delay, jitterFactor):
        self.max_attempts = max_attempts
        self.initial_delay = initial_delay
        self.max_delay = max_delay
        self.jitterFactor = jitterFactor
        self.attempts = 0

    def retry(self, func, *args, **kwargs):
        delay = self.initial_delay
        while self.attempts < self.max_attempts:
            try:
                return func(*args, **kwargs)
            except Exception as e:
                self.attempts += 1
                if self.attempts < self.max_attempts:
                    jitter = random.random() * self.jitterFactor
                    delay_with_jitter = delay * (1 + jitter)
                    time.sleep(min(delay_with_jitter, self.max_delay))
                    delay *= 2
                else:
                    raise e

def example_function():
    import random
    if random.random() < 0.5:
        raise Exception("Simulated error")
    else:
        return "Success"

backoff = Backoff(max_attempts=5, initial_delay=0.1, max_delay=10, jitterFactor=0.1)
print(backoff.retry(example_function))

backoff = Backoff(max_attempts=3, initial_delay=0.5, max_delay=5, jitterFactor=0.2)
print(backoff.retry(example_function))

backoff = Backoff(max_attempts=10, initial_delay=0.01, max_delay=30, jitterFactor=0.5)
print(backoff.retry(example_function))