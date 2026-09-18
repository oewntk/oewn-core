# (generated with --quick)

import oewn_xml.wordnet_xml
import re
import unittest
from typing import Any, Generator, Union

ascii_but_alphanum: tuple[tuple[str, str], ...]
dash_factory: oewn_xml.wordnet_xml.DashNameFactory
printable_ascii_but_alphanum: tuple[tuple[str, str], ...]
xml_id_char1_re: re.Pattern[Union[bytes, str]]
xml_id_start_char1_re: re.Pattern[str]

class XMLIDCharsTestCase(unittest.case.TestCase):
    def test_ascii_diacritics_range(self) -> None: ...
    def test_ascii_invalid_range(self) -> None: ...
    def test_ascii_non_letter_range(self) -> None: ...

def char_range(c1, c2) -> Generator[str, Any, None]: ...
def char_ranges(r) -> Generator[str, Any, None]: ...
def is_valid_xml_id_char(c) -> bool: ...
