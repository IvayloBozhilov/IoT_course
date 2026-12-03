"""TASK 4 — Subscribe through the SAME teacher PUB/SUB proxy."""
import zmq

TEACHER_IP = "CHANGE_ME"
TOPIC = "temp."

ctx = zmq.Context()
sub = ctx.socket(zmq.SUB)

# TODO: subscribers connect to tcp://<teacher-ip>:5558
# TODO: subscribe to TOPIC with setsockopt_string(zmq.SUBSCRIBE, ...)

while True:
    # TODO: receive and print a publication.
    # After it works with temp., try a narrower prefix such as temp.<your-name>.
    pass
