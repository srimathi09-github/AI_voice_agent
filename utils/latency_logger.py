import time
from contextlib import contextmanager

@contextmanager
def measure_latency(stage):

    start = time.time()

    yield

    end = time.time()

    latency = (end - start) * 1000

    print(f"{stage} latency: {latency:.2f} ms")