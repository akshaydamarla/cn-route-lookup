from io import StringIO
from pathlib import Path
from unittest import TestCase
from lookup import candidates, load_table


class Lookup(TestCase):
    def setUp(self):
        with Path(__file__).with_name("campus.csv").open() as f:
            self.routes = load_table(f)

    def test_host_route(self):
        self.assertEqual(candidates(self.routes, "10.20.4.7")[0].interface, "printer")

    def test_lower_metric_for_same_prefix(self):
        matches = candidates(self.routes, "10.20.4.8")
        self.assertEqual([r.interface for r in matches[:2]], ["lab", "lab-backup"])

    def test_default_and_unreachable(self):
        self.assertEqual(candidates(self.routes, "192.0.2.1")[0].interface, "uplink")
        self.assertEqual(candidates(self.routes[1:], "192.0.2.1"), [])

    def test_misaligned_network(self):
        with self.assertRaises(ValueError):
            load_table(StringIO("prefix,interface,metric\n10.20.4.9/24,lab,1"))
