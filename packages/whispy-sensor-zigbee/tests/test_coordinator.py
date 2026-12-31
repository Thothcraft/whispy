import json

import pytest

from whispy_sensor_zigbee.coordinator import Coordinator, CoordinatorError

ID = '1234567890abcdef:2'


class Wire:
    def __init__(self, data):
        self.data = data

    def write(self, packet):
        self.packet = packet
        prefix = b' '.join(packet.split()[:2])
        self.lines = iter([b'ZB_DATA,123\n', b'TC1 old {"ok":true}\n',
                           prefix + b' ' + json.dumps(self.data).encode() + b'\n'])

    def read_until(self, sep, limit):
        return next(self.lines, b'')


def test_inventory_and_power():
    w = Wire(dict(ok=True, devices=[ID, ID]))
    c = Coordinator('', factory=lambda: w)
    assert c.request()['devices'] == [ID]
    w.data = dict(ok=True, id=ID, power=True)
    assert c.request('power', ID, True)['power']
    assert w.packet.endswith(b'power 1234567890abcdef:2 1\n')
    with pytest.raises(CoordinatorError):
        c.request('power', ID, False)
    with pytest.raises(CoordinatorError):
        c.request('read', ID[:-1]+'3')
    w.data = dict(ok=True, id=ID, level=52)
    assert c.request('level', ID, 52)['level'] == 52
    w.data = dict(ok=False)
    with pytest.raises(CoordinatorError):
        c.request('open')


@pytest.mark.parametrize('args', [('open', ID), ('power', ID, 'off'), ('level', ID, 101),
                                  ('remove', ID+'\nopen'), ('read', 'ffffffffffffffff:255'),
                                  ('tx', ID), ('level', ID, True)])
def test_invalid(args):
    with pytest.raises(ValueError):
        Coordinator('').request(*args)

