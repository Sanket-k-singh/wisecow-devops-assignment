
import requests
import urllib3
import time
from datetime import datetime

# Suppress SSL warning for local self-signed certificate testing
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# Application configuration
url = "https://wisecow.local"
request_url = "https://127.0.0.1"

# Display heading
print("========== APPLICATION HEALTH CHECKER ==========")

# Record date and time
check_time = datetime.now()

print("Date and Time:", check_time)
print("Checking URL:", url)

# Check application health
try:
    start_time = time.time()

    response = requests.get(
        request_url,
        headers={"Host": "wisecow.local"},
        timeout=10,
        verify=False
    )

    end_time = time.time()

    # Calculate response time in milliseconds
    response_time = round((end_time - start_time) * 1000, 2)

    # Check HTTP status code
    if 200 <= response.status_code < 300:
        status = "UP"
    else:
        status = "NOT HEALTHY"

    print("Application Status:", status)
    print("HTTP Status Code:", response.status_code)
    print("Response Time:", response_time, "ms")

except requests.exceptions.Timeout:
    status = "DOWN"
    response_time = "N/A"

    print("Application Status: DOWN")
    print("Reason: Request timed out")

except requests.exceptions.ConnectionError:
    status = "DOWN"
    response_time = "N/A"

    print("Application Status: DOWN")
    print("Reason: Connection failed")

except requests.exceptions.RequestException as error:
    status = "DOWN"
    response_time = "N/A"

    print("Application Status: DOWN")
    print("Reason:", error)

# Display completion message
print("=================================================")

# Save monitoring results in log file
with open("application_health.log", "a", encoding="utf-8") as log_file:
    log_file.write(
        f"Date: {check_time} | "
        f"URL: {url} | "
        f"Status: {status} | "
        f"Response Time: {response_time} ms\n"
    )

print("Report saved to application_health.log")
