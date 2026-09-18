# (generated with --quick)

import argparse
import oewn_core.wordnet
import os
import re
import sys
import time
import xml.sax
import xml.sax.handler
from typing import Any, Optional, Union

ContentHandler: type[xml.sax.handler.ContentHandler]
Entry: type[oewn_core.wordnet.Entry]
Example: type[oewn_core.wordnet.Example]
PartOfSpeech: type[oewn_core.wordnet.PartOfSpeech]
Pronunciation: type[oewn_core.wordnet.Pronunciation]
Sense: type[oewn_core.wordnet.Sense]
Synset: type[oewn_core.wordnet.Synset]
VerbFrame: type[oewn_core.wordnet.VerbFrame]
WordnetModel: type[oewn_core.wordnet.WordnetModel]
duration: float
end_time: float
start_time: float

class SAXParser(xml.sax.handler.ContentHandler):
    __doc__: str
    defn: Optional[str]
    discriminant_pattern: str
    entries: list[oewn_core.wordnet.Entry]
    entry: Optional[oewn_core.wordnet.Entry]
    entry_resolver: dict[str, oewn_core.wordnet.Entry]
    example: Optional[str]
    example_source: Optional[str]
    ili_defn: Optional[str]
    lexicon: Optional[oewn_core.wordnet.WordnetModel]
    member_resolver: dict[tuple[str, str], oewn_core.wordnet.Entry]
    pronunciation: Optional[str]
    pronunciation_variety: Optional[str]
    sense: Optional[oewn_core.wordnet.Sense]
    sense_resolver: dict[str, oewn_core.wordnet.Sense]
    synset: Optional[oewn_core.wordnet.Synset]
    synset_resolver: dict[str, oewn_core.wordnet.Synset]
    synsets: list[oewn_core.wordnet.Synset]
    usage: Optional[str]
    verbframes: list[oewn_core.wordnet.VerbFrame]
    def __init__(self) -> None: ...
    def characters(self, content) -> None: ...
    def endElement(self, name) -> None: ...
    def get_parsed(self) -> oewn_core.wordnet.WordnetModel: ...
    def startElement(self, name, attrs) -> None: ...

def from_xml_sense_id(xml_sensekey, name_factory = ...) -> Any: ...
def from_xml_synset_id(xml_synsetid: str) -> str: ...
def load(home: str, extend: bool = ..., resolve: bool = ..., verbose: bool = ...) -> oewn_core.wordnet.WordnetModel: ...
def load_core(wordnet_file) -> oewn_core.wordnet.WordnetModel: ...
def main() -> oewn_core.wordnet.WordnetModel: ...
def make_member(xml_member: str, entry_resolver) -> str: ...
def make_members(xml_members: str, entry_resolver) -> list[str]: ...
def make_sense_id(xml_senseid: str) -> str: ...
def make_synset_id(xml_synsetid: str) -> str: ...
def parse(source: Union[str, os.PathLike[str], xml.sax._SupportsReadClose[Union[bytes, str]]], handler: xml.sax.handler.ContentHandler, errorHandler: xml.sax.handler.ErrorHandler = ...) -> None: ...
