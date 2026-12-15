from typing import Literal
from _typeshed import Incomplete

import uuid
from datetime import datetime
from typing import List, Dict, Tuple
from oewn_core.ids import is_sense_key, is_synset_id
from oewn_core.wordnet import WordnetModel, Sense, Entry, Synset, Pronunciation, Example, VerbFrame
from oewn_xml.wordnet_xml import to_xml_sense_id, to_xml_synset_id, escape_xml_lit, to_xml_entry_id

I: Literal['  '] = '  '


def lexicon_to_xml(wn: WordnetModel, out: Incomplete, comments: Incomplete = None) -> None: ...


def entry_to_xml(entry: Entry, out: Incomplete, comments: Incomplete) -> None: ...


def sense_to_xml(sense: Sense, out: Incomplete, comments: Incomplete) -> None: ...


def synset_to_xml(synset: Synset, member_resolver: Dict[Tuple[str, str], Entry], out: Incomplete, comments: Incomplete) -> None: ...


def lemma_to_xml(lemma: str, pos: str, pronunciations: List[Pronunciation], out: Incomplete) -> None: ...


def pronunciation_to_xml(pronunciation: Pronunciation, out: Incomplete) -> None: ...


def form_to_xml(form: str, out: Incomplete) -> None: ...


def definition_to_xml(definition: str, out: Incomplete, is_ili: Incomplete = False) -> None: ...


def example_to_xml(example: str | Example, indent: int, out: Incomplete) -> None: ...


def usage_to_xml(usage: str, out: Incomplete) -> None: ...


def synset_relation_to_xml(synset_relation: Synset.Relation, out: Incomplete, comments: Incomplete) -> None: ...


def sense_relation_to_xml(sense_relation: Sense.Relation, out: Incomplete, comments: Incomplete) -> None: ...


def verbframe_to_xml(verbframe: VerbFrame, out: Incomplete) -> None: ...


def make_entry_id_from_entry(entry: Incomplete) -> str: ...


def make_entry_id_from_member(lemma: str, synsetid: str, member_resolver: Dict[Tuple[str, str], Entry]) -> str: ...


def save(wn: WordnetModel, path: Incomplete) -> None: ...
