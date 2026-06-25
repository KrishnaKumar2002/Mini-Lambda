import time
import httpx

URL = "http://127.0.0.1:8000/invoke"
CODE = "print('snapshot warm start')"


def benchmark(iterations: int = 5) -> None:
    client = httpx.Client(timeout=30.0)
    results = []
    for i in range(iterations):
        start = time.perf_counter()
        response = client.post(URL, json={"code": CODE})
        elapsed = time.perf_counter() - start
        results.append(elapsed * 1000)
        print(f"iteration={i+1} status={response.status_code} time={elapsed*1000:.1f}ms")
    print(f"snapshot-like average={sum(results)/len(results):.1f}ms")


if __name__ == "__main__":
    benchmark()
