"""TASK 1 — Send simulated temperature to the teacher REP collector."""
import random
import time
import zmq

NAME = "CHANGE_ME"
TEACHER_IP = "CHANGE_ME"

ctx = zmq.Context()
req = ctx.socket(zmq.REQ)

# TODO: connect to tcp://<teacher-ip>:5555

while True:
    temp = 22.0 + random.random() * 5.0
    message = f"TEMP|{NAME}|{temp:.2f}"

    # TODO: send the message.
    # TODO: receive the REP acknowledgement before sending the next request.

    time.sleep(2)
