import psutil
import shutil
import socket
import emails


def generate_report_error():
    report = []

    cpu_usage = psutil.cpu_percent(0.1)
    if cpu_usage > 80:
        report.append("Error - CPU usage is over 80%")

    total_disk, used_disk, free_disk = shutil.disk_usage("/")
    if (total_disk / free_disk * 100) < 20:
        report.append("Error - Available disk space is less than 20%")

    ram = psutil.virtual_memory()
    if ram[1] * 1000000 < 500:
        report.append("Error - Available memory is less than 500MB")

    try:
        socket.gethostbyname("localhost")
    except socket.error:
        report.append("Error - localhost cannot be resolved to 127.0.0.1")

    return report


def main():
    report = generate_report_error()
    emails.generate_email(report, "automation@example.com", "{username}@example.com",
                          "Please check your system and resolve the issue as soon as possible",)
