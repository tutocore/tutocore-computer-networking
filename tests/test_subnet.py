import unittest
from subnet_lab import describe
class SubnetTests(unittest.TestCase):
    def test_28(self):
        d=describe('192.0.2.17/28')
        self.assertEqual(d['network'],'192.0.2.16')
        self.assertEqual(d['netmask'],'255.255.255.240')
        self.assertEqual(d['first_host'],'192.0.2.17')
        self.assertEqual(d['last_host'],'192.0.2.30')
        self.assertEqual(d['host_count'],14)
    def test_31_32(self):
        self.assertEqual(describe('192.0.2.16/31')['host_count'],2)
        self.assertEqual(describe('192.0.2.17/32')['host_count'],1)
