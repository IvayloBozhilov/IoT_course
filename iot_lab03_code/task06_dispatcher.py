"""TASK 6 — Implement your own local PUSH dispatcher."""
from itertools import cycle
import time
import zmq

ctx = zmq.Context()
push = ctx.socket(zmq.PUSH)

# TODO: the stable dispatcher should bind to tcp://*:5557

jobs = cycle([
    ("MOVE_PACKAGE", "A", "B"),
    ("SORT_PACKAGE", "green", "bin-3"),
    ("INSPECT_PACKAGE", "camera", "line-2"),
])

time.sleep(2)

for job_id in range(1, 31):
    action, arg1, arg2 = next(jobs)
    message = f"JOB|{job_id:04d}|{action}|{arg1}|{arg2}"

    # TODO: PUSH the job.

    time.sleep(0.8)
