import sys
import os
import threading

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from mini_network import run_server, run_client


def test_echo_roundtrip():
    port_holder, ready = [], threading.Event()
    t = threading.Thread(
        target=run_server,
        args=(port_holder, ready, b"echo:"),
        daemon=True,
    )
    t.start()
    assert ready.wait(5), "server did not start"
    reply = run_client(port_holder[0], b"hello network")
    t.join(5)
    assert not t.is_alive()
    assert reply == b"echo:hello network"


def test_custom_response_and_message():
    port_holder, ready = [], threading.Event()
    t = threading.Thread(
        target=run_server,
        args=(port_holder, ready, b"pong:"),
        daemon=True,
    )
    t.start()
    ready.wait(5)
    reply = run_client(port_holder[0], b"ping")
    t.join(5)
    assert reply == b"pong:ping"
