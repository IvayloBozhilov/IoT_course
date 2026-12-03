"""TASK 3 — Publish temperature through the teacher XSUB/XPUB proxy."""
import random
import time
import zmq

NAME = "CHANGE_ME"
TEACHER_IP = "CHANGE_ME"

ctx = zmq.Context()
pub = ctx.socket(zmq.PUB)

# TODO: publishers connect to tcp://<teacher-ip>:5556

# Give PUB/SUB a short moment for the connection/subscriptions to propagate.
time.sleep(0.7)

while True:
    temp = 22.0 + random.random() * 5.0

    # TODO: publish one string in the form: temp.<name> <value>

    time.sleep(2)
