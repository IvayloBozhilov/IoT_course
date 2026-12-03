"""TASK 5 — Act as one interchangeable actuator in the teacher worker pool."""
import argparse
import time
import zmq

parser = argparse.ArgumentParser()
parser.add_argument("name", nargs="?", default="actuator-A")
parser.add_argument("--teacher-ip", default="CHANGE_ME")
args = parser.parse_args()

ctx = zmq.Context()
pull = ctx.socket(zmq.PULL)

# TODO: connect to tcp://<teacher-ip>:5557

while True:
    # TODO: receive one JOB message.
    # Message format: JOB|id|action|arg1|arg2
    # TODO: parse it and print which actuator received which job.
    # TODO: simulate execution with a short time.sleep(...).
    pass
