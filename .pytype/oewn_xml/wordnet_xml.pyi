from typing import ClassVar, Literal
from _typeshed import Incomplete

import re
from abc import abstractmethod, ABC
from typing import Any, Dict, Tuple, TypeVar, Callable

unconstrained: Literal[False] = False
xml_id_punct: Literal[':_'] = r':_'
xml_id_punct_not_first: Literal['\\-\\.·'] = r'\-\.·'
xml_id_az: Literal['A-Za-z'] = r'A-Za-z'
xml_id_num: Literal['0-9'] = r'0-9'
xml_id_extend: Literal['\\xC0-\\xD6\\xD8-\\xF6\\xF8-\\u02FF\\u0370-\\u037D\\u037F-\\u1FFF\\u200C-\\u200D\\u2070-\\u218F\\u2C00-\\u2FEF\\u3001-\\uD7FF\\uF900-\\uFDCF\\uFDF0-\\uFFFD\\U00010000-\\U000EFFFF'] = (r'\xC0-\xD6'  # Latin letters with diacritics
    r'\xD8-\xF6'  # Additional Latin letters with diacritics
    r'\xF8-\u02FF'  # Extended Latin letters and characters from the Latin Extended-A, Greek, and other blocks
    r'\u0370-\u037D'  # Greek letters and many characters from scripts such as Coptic, Armenian, Hebrew, Arabic, and more
    r'\u037F-\u1FFF'  # Greek letters and many characters from scripts such as Coptic, Armenian, Hebrew, Arabic, and more
    r'\u200C-\u200D'  # Zero Width Non-Joiner (ZWNJ) and Zero Width Joiner (ZWJ), used in scripts like Arabic and Indic.
    r'\u2070-\u218F'  # Superscripts, subscripts, and various other symbols.
    r'\u2C00-\u2FEF'  # Characters from the Glagolitic and other historical scripts.
    r'\u3001-\uD7FF'  # Characters from many Asian scripts, including Chinese, Japanese, and Korean ideographs
    r'\uF900-\uFDCF'  # Compatibility ideographs and Arabic presentation forms
    r'\uFDF0-\uFFFD'  # Compatibility ideographs and Arabic presentation forms
    r'\U00010000-\U000EFFFF')
xml_id_extend_not_first: Literal['\\u0300-\\u036F\\u203F-\\u2040'] = (r'\u0300-\u036F'  # Combining diacritical marks that can modify the preceding character.
    r'\u203F-\u2040')
xml_id_start_char: LiteralString
xml_id_char: LiteralString
xml_id_start_char1: LiteralString
xml_id_char1: LiteralString
xml_id_start_char1_re: re.Pattern[str]
xml_id_char1_re: re.Pattern
xml_id: LiteralString
xml_id_re: re.Pattern


def is_valid_xml_id_char(c: Incomplete) -> bool: ...


def is_valid_xml_id(s: Incomplete) -> bool: ...


def split_at_last(s: Incomplete, c: Incomplete) -> Tuple[Any, Any]: ...


class NameFactory(ABC):
    @abstractmethod
    def escape_lemma(self, lemma: str) -> str: ...

    @abstractmethod
    def unescape_lemma(self, esc_lemma: str) -> str: ...

    @abstractmethod
    def escape_sensekey(self, sensekey: str) -> str: ...

    @abstractmethod
    def unescape_sensekey(self, esc_sensekey: str) -> str: ...


class LegacyNameFactory(NameFactory):
    def escape_lemma(self, lemma: Incomplete) -> str: ...

    def unescape_lemma(self, esc_lemma: Incomplete) -> Incomplete: ...

    xml_percent_sep: ClassVar[Literal['__']] = '__'
    xml_colon_sep: ClassVar[Literal['.']] = '.'

    def escape_sensekey(self, sensekey: Incomplete) -> str: ...

    def unescape_sensekey(self, esc_sensekey: Incomplete) -> str: ...


class DashNameFactory(NameFactory):
    esc_char_escapes: Dict[str, str]
    base_char_escapes: Dict[str, str]
    extra_char_escapes: Dict[str, str]
    sk_char_escapes: Dict[str, str]
    char_escapes: Dict[str, str]
    char_escapes_reverse: Dict[str, str]
    char_escapes_for_sk: Dict[str, str]
    char_escapes_for_sk_reverse: Dict[str, str]
    xml_colon_sep: Incomplete
    xml_percent_sep: Incomplete

    def __init__(self, main_separator: Incomplete, minor_separator: Incomplete) -> None: ...

    def escape_lemma(self, lemma: Incomplete) -> str: ...

    def unescape_lemma(self, esc_lemma: Incomplete) -> Incomplete: ...

    def escape_lemma_in_sensekey(self, lemma: Incomplete) -> str: ...

    def unescape_lemma_in_sensekey(self, esc_lemma: Incomplete) -> Incomplete: ...

    def escape_sensekey(self, sensekey: Incomplete) -> str: ...

    def unescape_sensekey(self, esc_sensekey: Incomplete) -> str: ...


legacy_factory: LegacyNameFactory
middledot: Literal['·'] = '·'
dash_factory: DashNameFactory
default_factory: NameFactory


def escape_lemma(lemma: Incomplete) -> str: ...


def unescape_lemma(esc_lemma: Incomplete) -> str: ...


def escape_sensekey(sensekey: Incomplete) -> str: ...


def unescape_sensekey(esc_sensekey: Incomplete) -> str: ...


key_prefix: Literal['oewn-'] = 'oewn-'
key_prefix_len: int


def is_valid_xml_oewn_id(_: Incomplete) -> Incomplete: ...


def to_xml_synset_id(synsetid: str) -> str: ...


def from_xml_synset_id(xml_synsetid: str) -> str: ...


def to_xml_entry_id(lemma: str, pos: str, discriminant: str | None = None, name_factory: Incomplete = ...) -> str: ...


def from_xml_entry_id(xml_entry_id: str, name_factory: Incomplete = ...) -> Tuple[str, str, str | None]: ...


def to_xml_sense_id(sensekey: Incomplete, name_factory: Incomplete = ...) -> str: ...


def from_xml_sense_id(xml_sensekey: Incomplete, name_factory: Incomplete = ...) -> Incomplete: ...


def escape_xml_lit(lit: Incomplete) -> Incomplete: ...
