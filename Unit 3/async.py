# Demo program 1
import asyncio
import time

def call_api(url):
     print(f"calling api for image")
     time.sleep(3)
     print(f"received api response for --{url} !!!")

def download_image(name):
     print("starting download")
     call_api(f"images.com/download/{name}")
     print(f"done downloadig --{name}")

start = time.time()

download_image("image-1.jpg")
download_image("image-2.jpg")

time_taken = time.time() - start

print(f"Total time taken {time_taken:.2f}")
#async def greet():
#   print("Hello")
#   await asyncio.sleep(4)
#   print("Welcome to Asyncio")
#await greet() is used only in jupyter notebook
#asyncio.run(greet())

