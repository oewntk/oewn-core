from _typeshed import Incomplete

import unittest
from oewn_xml.wordnet_xml import (
    escape_lemma, unescape_lemma, from_xml_entry_id, to_xml_entry_id,
    escape_sensekey, unescape_sensekey, to_xml_sense_id, from_xml_sense_id,
    legacy_factory, DashNameFactory, is_valid_xml_id, is_valid_xml_oewn_id)
from tests.utils import is_valid_xsd_id, make_dummy_sk


def try_is_valid_xsd_id(_id: Incomplete) -> None: ...


class XMLIDTestCase(unittest.TestCase):
    def expect_valid_xsd_id(self, _id: Incomplete) -> None: ...

    def expect_not_valid_xsd_id(self, _id: Incomplete) -> None: ...

    def test_rogue(self) -> None: ...

    def test_rogue_xsd_id(self) -> None: ...

    def test_xsd_id(self) -> None: ...
