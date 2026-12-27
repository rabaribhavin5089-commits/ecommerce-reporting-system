import time
import urllib.request
import statistics

URL = "http://127.0.0.1:8000/reports/customers"
times = []

print("Starting Performance Test...")

for i in range(50):
    start = time.perf_counter()

    try:
        with urllib.request.urlopen(URL) as response:
            response.read()
            if response.status != 200:
                print("Request failed:", response.status)

        end = time.perf_counter()
        times.append((end - start) * 1000)

    except Exception as e:
        print("Error:", e)

if times:
    print("\nPerformance Test Results")
    print("Successful Requests:", len(times))
    print("Average Response Time:", round(statistics.mean(times), 2), "ms")
    print("Minimum Response Time:", round(min(times), 2), "ms")
    print("Maximum Response Time:", round(max(times), 2), "ms")