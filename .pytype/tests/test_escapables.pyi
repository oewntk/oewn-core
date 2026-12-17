from typing import ClassVar, Literal

import unittest
from oewn_xml.wordnet_xml import DashNameFactory, is_valid_xml_id
from tests.model import wn
from tests.utils import collect_entries_for_escapes, print_as_dictionary, generate_senseid_from_sensekey, is_parsable_xml_sensekey, is_valid_xsd_id


class EscapablesTestCase(unittest.TestCase):
    limit: ClassVar[Literal[5]] = 5

    def test_escapables(self) -> None: ...
