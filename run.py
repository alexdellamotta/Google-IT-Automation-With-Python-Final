#!/usr/bin/env python3

import sys
import requests
import os


def process_files(directory):
    text_files = os.listdir(directory)
    json_files_list = []
    for file in text_files:
        if file.endswith(".txt"):
            file_path = os.path.join(directory, file)
            with open(file_path, "r") as text:
                content = text.readlines()
                json_file = {
                    "name": content[0].strip(),
                    "weight": int(content[1].split(" ")[0]),
                    "description": content[2].strip(),
                    "image_name": file
                }
                json_files_list.append(json_file)
    return json_files_list


def post_files(url, json_files):
    url = url
    post = requests.post(url, json=json_files)
    status = post.status_code
    return status


def main(url, directory):
    json_files = process_files(directory)
    print(post_files(url, json_files))

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])