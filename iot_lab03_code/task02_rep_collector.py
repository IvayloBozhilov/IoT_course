"""TASK 2 — Implement your own REP telemetry collector."""
import zmq

ctx = zmq.Context()
rep = ctx.socket(zmq.REP)

# TODO: bind the REP socket to tcp://*:5555

while True:
    # TODO: receive one TEMP|name|value message.
    # TODO: split and validate it.
    # TODO: print the device name and temperature.
    # TODO: reply exactly once, for example OK|stored.
    pass
