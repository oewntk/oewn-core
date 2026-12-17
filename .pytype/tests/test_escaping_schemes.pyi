from typing import ClassVar, Literal
from _typeshed import Incomplete

import random
import unittest
from typing import Tuple, Generator
from oewn_xml.wordnet_xml import dash_factory, is_valid_xml_id
from tests.model import wn
from tests.utils import collect_entries_for_escapes, is_valid_xsd_id, generate_legacy_senseid_from_sensekey, generate_senseid_from_sensekey


def generate_sense_ids(some_entries: Incomplete, limit: Incomplete = 3) -> Generator[Tuple[str, str, str], None, None]: ...


class EscapeSchemesTestCase(unittest.TestCase):
    limit: ClassVar[Literal[5]] = 5

    def test_compare_escape_schemes_on_random_samples(self) -> None: ...

    def test_compare_escape_schemes_escapables_on_escape_cases(self) -> None: ...

    def test_validity_on_escapables(self) -> None: ...
