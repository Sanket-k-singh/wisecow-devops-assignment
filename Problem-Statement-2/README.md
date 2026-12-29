# Problem Statement 2 – Python Automation Scripts

This project contains two Python-based system monitoring and health-checking scripts.

## 1. System Health Monitoring

**File:** `system_health.py`

Monitors system resources, including:

- CPU usage
- RAM usage
- Disk usage
- Number of running processes
- Top 5 RAM-consuming processes

**Alert thresholds:**
- CPU usage above 80%
- RAM usage above 80%
- Disk usage above 80%

The monitoring report is saved in `system_health.log`.

## 2. Application Health Checker

**File:** `application_health.py`

Checks application availability by:

- Sending an HTTP request.
- Checking the HTTP response status code.
- Measuring response time.
- Reporting whether the application is UP or DOWN.
- Handling connection failures and request timeouts.

The monitoring results are saved in `application_health.log`.

The script is configured to test the local Wisecow application at `https://wisecow.local`.

## Prerequisites

- Python 3
- pip

Install the required libraries:

```bash
pip install psutil requests
```

## How to Run

Run the system health monitoring script:

```bash
python system_health.py
```

Run the application health checker:

```bash
python application_health.py
```

## Project Structure

```text
Problem-Statement-2/
│
├── system_health.py
├── system_health.log
├── application_health.py
├── application_health.log
└── README.md
```

## Technologies Used

- Python
- psutil
- Requests
- HTTP monitoring
- System resource monitoring

## Purpose

These scripts demonstrate basic Python automation for system monitoring, application availability checks, threshold-based alerts, and logging.