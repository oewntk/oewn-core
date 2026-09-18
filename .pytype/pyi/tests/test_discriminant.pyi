# (generated with --quick)

import unittest
from typing import Optional

class DiscriminantTestCase(unittest.case.TestCase):
    def test_discriminant(self) -> None: ...

def from_xml_entry_id(xml_entry_id: str, name_factory = ...) -> tuple[str, str, Optional[str]]: ...
def to_xml_entry_id(lemma: str, pos: str, discriminant: Optional[str] = ..., name_factory = ...) -> str: ...
