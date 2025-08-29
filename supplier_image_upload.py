#!/usr/bin/env python3

import sys
import os
import requests


def image_upload(url, directory):

    image_list = []

    for file in os.listdir(directory):
        if file.endswith(".jpeg"):
            file_path = os.path.join(os.getcwd(), directory, file)
            image_list.append(("images", (f"{file}", open(file_path, "rb"), "image/jpeg")))

    post = requests.post(url=url, files=image_list)
    return post.status_code


def main(url, directory):
    print(image_upload(url, directory))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])

