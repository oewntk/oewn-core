from _typeshed import Incomplete

from typing import Any, List, Dict, Tuple
from oewn_core.wordnet import Synset, Sense
from oewn_xml.wordnet_xml import dash_factory, legacy_factory, to_xml_sense_id, from_xml_sense_id, is_valid_xml_id, split_at_last


def collect_entries_for_escapes(entries: Incomplete, escape_map: Incomplete) -> Dict[Any, List]: ...


def print_as_dictionary(r: Incomplete, limit: Incomplete = 5) -> None: ...


def dump(s: Synset | Sense) -> None: ...


def make_dummy_sk(lemma: Incomplete) -> str: ...


def make_sk(lemma: Incomplete, lex_sense: Incomplete) -> str: ...


def is_valid_xsd_id(s: Incomplete) -> bool: ...


def is_parsable_sensekey(sk: Incomplete) -> bool: ...


def is_parsable_xml_sensekey(sk: Incomplete) -> bool: ...


def generate_senseid_from_sensekey(sk: str) -> Tuple[str, str, str]: ...


def generate_legacy_senseid_from_sensekey(sk: Incomplete) -> Tuple[str, str, str]: ...
