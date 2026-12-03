"""TASK 6 — Run two copies, e.g. actuator-A and actuator-B."""
import argparse
import time
import zmq

parser = argparse.ArgumentParser()
parser.add_argument("name", nargs="?", default="actuator-A")
parser.add_argument("--dispatcher-ip", default="127.0.0.1")
args = parser.parse_args()

ctx = zmq.Context()
pull = ctx.socket(zmq.PULL)

# TODO: workers connect to tcp://<dispatcher-ip>:5557

while True:
    # TODO: receive JOB|id|action|arg1|arg2
    # TODO: print START/DONE lines containing args.name and job id.
    # TODO: use a small sleep to simulate actuator execution.
    pass
