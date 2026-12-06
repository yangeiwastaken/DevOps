# test_dosak.py
from dosak.modules.health import check_port, check_disk_usage

def test_closed_port():
    # Test a port that is almost certainly closed
    ok, msg = check_port(9999)
    assert ok is False
    assert "CLOSED" in msg

def test_disk_usage():
    ok, msg = check_disk_usage(80)
    assert ok is True
    assert "OK" in msg

