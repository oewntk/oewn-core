import unittest
from oewn_core.rels import SenseRelType, SENSE_RELATION_HAS_INVERSE_KEY


class RelsTestCase(unittest.TestCase):
    def test_inverse_key(self) -> None: ...

    def test_symmetric_rel(self) -> None: ...

    def test_uniqueness(self) -> None: ...
