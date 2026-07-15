import subprocess
import time

CONTAINER = "clab-isro-aiops-branch1"
INTERFACE = "eth1"

print("Applying 100 ms delay...")

subprocess.run([
    "sudo",
    "docker",
    "exec",
    CONTAINER,
    "tc",
    "qdisc",
    "replace",
    "dev",
    INTERFACE,
    "root",
    "netem",
    "delay",
    "100ms"
])

print("Delay applied. Waiting for 2 minutes...")
time.sleep(120)

print("Removing delay...")

subprocess.run([
    "sudo",
    "docker",
    "exec",
    CONTAINER,
    "tc",
    "qdisc",
    "del",
    "dev",
    INTERFACE,
    "root"
])

print("Done!")
