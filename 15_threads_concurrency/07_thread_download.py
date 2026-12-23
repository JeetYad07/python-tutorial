import threading
import requests
import time


def download(url):
    print(f"Image download is starting...")
    res = requests.get(url)
    print(f"Finish downloading from {url},size:{len(res.content)} bytes")

urls = [
    "https://httpbin.org/image/jpeg",
    "https://httpbin.org/image/png",
    "https://httpbin.org/image/svg",
]

start = time.time()
threads = []
for url in urls:
    t1 = threading.Thread(target=download,args=(url,))
    t1.start()
    threads.append(t1)

for t in threads:
    t.join()

end = time.time()

print(f"Images downloaded in {end - start:.2f} seconds")

