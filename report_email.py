#!/usr/bin/env python3

import sys
import os
import reports
import datetime
import emails


def data_process(directory):
    data = []
    for file in os.listdir(directory):
        with open(file) as description:
            data = description.readlines()
            data.append(data["name: ", 0])
            data.append(data["weight: ", 1])
    return data


def main(directory):
    paragraph = data_process(directory)
    date = datetime.datetime.now()
    attachment = "/tmp/processed.pdf"
    title = "Processed Update on " + date
    reports.generate_report(attachment, title, paragraph)
    message = emails.generate_email("Upload Completed - Online Fruit Store", "automation@example.com",
                          "username@example.com", "All fruits are uploaded to our website successfully."
                        " A detailed list is attached to this email.", "/tmp/processed.pdf")
    emails.send_email(message)


if __name__ == "__main__":
    """Specify the directory of the data you want to process"""
    main(sys.argv[1])
