import urllib.request
import sys
import time

print("Waiting for the app to start...")
for i in range(15):
    try:
        response = urllib.request.urlopen("http://localhost:5001", timeout=2)
        if response.getcode() == 200:
            print("Health check passed!")
            sys.ext(0)

    except Exception:
        pass
    time.sleep(1)

print("Health check failed: The app did not respond in time.")
sys.exit(1)
