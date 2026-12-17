from typing import ClassVar, Literal
from _typeshed import Incomplete

import argparse
import re
import sys
import time
from typing import Optional, List, Dict, Tuple
from xml.sax import parse
from xml.sax.handler import ContentHandler
from oewn_core.wordnet import WordnetModel, Entry, Sense, Synset, PartOfSpeech, Pronunciation, Example, VerbFrame
from oewn_xml.wordnet_xml import from_xml_synset_id, from_xml_sense_id


def make_synset_id(xml_synsetid: str) -> str: ...


def make_sense_id(xml_senseid: str) -> str: ...


def make_member(xml_member: str, entry_resolver: Incomplete) -> str: ...


def make_members(xml_members: str, entry_resolver: Incomplete) -> List[str]: ...


class SAXParser(ContentHandler):
    defn: str | None
    entries: list[Entry]
    entry: Entry | None
    entry_resolver: dict[str, Entry]
    example: str | None
    example_source: str | None
    ili_defn: str | None
    lexicon: WordnetModel | None
    member_resolver: dict[tuple[str, str], Entry]
    pronunciation: str | None
    pronunciation_variety: str | None
    sense: Sense | None
    sense_resolver: dict[str, Sense]
    synset: Synset | None
    synset_resolver: dict[str, Synset]
    synsets: list[Synset]
    usage: str | None
    verbframes: list[VerbFrame]

    def __init__(self) -> None: ...

    discriminant_pattern: ClassVar[Literal['\\-\\d+$']] = r'\-\d+$'

    def startElement(self, name: Incomplete, attrs: Incomplete) -> None: ...

    def endElement(self, name: Incomplete) -> None: ...

    def characters(self, content: Incomplete) -> None: ...

    def get_parsed(self) -> WordnetModel: ...


def load_core(wordnet_file: Incomplete) -> WordnetModel: ...


def load(home: str, extend: bool = False, resolve: bool = False, verbose: bool = False) -> WordnetModel: ...


def main() -> WordnetModel: ...
