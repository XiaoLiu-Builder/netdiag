import unittest

from netdiag.core import check_http, check_tcp, dns_lookup, split_target


class TestParse(unittest.TestCase):
    def test_split_target(self):
        self.assertEqual(split_target("example.com:443"), ("example.com", 443))
        self.assertEqual(split_target("example.com"), ("example.com", None))


class TestChecks(unittest.TestCase):
    def test_dns_localhost(self):
        res = dns_lookup("localhost")
        self.assertIsNone(res["error"])
        self.assertIsInstance(res["ips"], list)

    def test_tcp_closed_port_is_unreachable(self):
        res = check_tcp("127.0.0.1", 1, timeout=1.0)
        self.assertFalse(res["reachable"])
        self.assertIsNotNone(res["error"])

    def test_http_unreachable_degrades_gracefully(self):
        res = check_http("http://127.0.0.1:1/", timeout=1.0)
        self.assertIsNone(res["status"])
        self.assertIsNotNone(res["error"])

    def test_tcp_open_localhost_contract(self):
        # Structure must be consistent whether reachable or not.
        res = check_tcp("127.0.0.1", 1, timeout=1.0)
        self.assertIn("elapsed_ms", res)
        self.assertIn("reachable", res)


if __name__ == "__main__":
    unittest.main()
