import os
import subprocess
from time import sleep
subprocess.run(["ls"])
print("Hello DevOps")
print("Current Directory:",os.getcwd())
name="Rakshith Gowda M R"
for char in name:
	print(char,end=" ")
	sleep(0.5)
print("\n")
