import sys
import unittest
from typing import Tuple
from oewn_xml.wordnet_xml import dash_factory, is_valid_xml_id, is_valid_xml_id_char, escape_lemma, unescape_lemma, escape_sensekey, unescape_sensekey


class WordnetXMLTestCase(unittest.TestCase):
    def test_valid_char(self) -> None: ...

    def test_valid_ids(self) -> None: ...

    def test_valid_escape_keys(self) -> None: ...

    def test_valid_escape_unescape_lemmas(self) -> None: ...

    def test_valid_escape_unescape_sensekeys(self) -> None: ...


def lemma_escape_unescape(l: str) -> Tuple[str, str] | None: ...


def sensekey_escape_unescape(sk: str) -> Tuple[str, str] | None: ...


def make_yaml_sense_key(lemma: str, ss_type: int, lex_filenum: int, lexid: int, head: str | None, head_id: int | None) -> str: ...


some_lemmas: Tuple[str, ...]
some_illegal_lemmas: Tuple[str, ...]
some_lemmas_with_percent_or_colon: Tuple[str, ...]
