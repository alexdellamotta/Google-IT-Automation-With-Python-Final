#!/usr/bin/env python3

from PIL import Image
import os
import sys


def resize_convert(directory):
    images = os.listdir(directory)
    size = (600, 400)
    for image in images:

        if not image.endswith(".tiff"):
            continue

        image_path = os.path.join(os.getcwd(), directory, image)

        (Image.open(image_path).convert("RGB").resize(size)
         .save(image_path.replace(".tiff", ".jpeg"),
               format="JPEG"))


if __name__ == "__main__":
    resize_convert(sys.argv[1])
