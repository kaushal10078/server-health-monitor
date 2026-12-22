import urllib.request
import urllib.error
import time
import psutil
import logging
from datetime import datetime

url = "http://127.0.0.1:9000"

logging.basicConfig(
    filename="server.log",
    level=logging.INFO,
    format="%(asctime)s - %(message)s"
)

try:
    while True:
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        cpu = psutil.cpu_percent(interval=1)
        ram = psutil.virtual_memory().percent
        disk = psutil.disk_usage("/").percent

        try:
            start = time.perf_counter()

            with urllib.request.urlopen(url, timeout=5) as response:
                elapsed = time.perf_counter() - start

                result = (
                    f"Server: UP | "
                    f"Status: {response.status} | "
                    f"Response: {elapsed * 1000:.2f} ms"
                )

        except urllib.error.HTTPError as error:
            result = f"HTTP ERROR | Status: {error.code}"

        except (urllib.error.URLError, TimeoutError):
            result = "Server: DOWN"

        report = (
            f"{result} | CPU: {cpu}% | "
            f"RAM: {ram}% | Disk: {disk}%"
        )

        print("-" * 50)
        print(now)
        print(report)

        logging.info(report)

        time.sleep(5)

except KeyboardInterrupt:
    print("\nMonitoring stopped.")
