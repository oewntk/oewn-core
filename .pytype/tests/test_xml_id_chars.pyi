from _typeshed import Incomplete

import unittest
from typing import Any, Generator, Tuple
from oewn_xml.wordnet_xml import dash_factory, is_valid_xml_id_char, xml_id_start_char1_re, xml_id_char1_re


def char_range(c1: Incomplete, c2: Incomplete) -> Generator[str, Any, None]: ...


def char_ranges(r: Incomplete) -> Generator[str, Any, None]: ...


ascii_but_alphanum: Tuple[Tuple[str, str], ...]
printable_ascii_but_alphanum: Tuple[Tuple[str, str], ...]


class XMLIDCharsTestCase(unittest.TestCase):
    def test_ascii_non_letter_range(self) -> None: ...

    def test_ascii_invalid_range(self) -> None: ...

    def test_ascii_diacritics_range(self) -> None: ...
