from _typeshed import Incomplete

import argparse
import re
import sys
from collections import Counter
from typing import Dict, Pattern, Tuple
from oewn_core.ids import is_synset_id, is_sense_key
from oewn_core.wordnet import Entry, Synset, Sense, PartOfSpeech, WordnetModel

do_not_break_on_error: bool = False
skip_symmetry: bool = False


class ValidationError(Exception):
    message: Incomplete

    def __init__(self, message: Incomplete) -> None: ...


def warn(message: str) -> None: ...


valid_id: Pattern
valid_lemma: str
valid_head: str
valid_sense_id: Pattern
valid_synset_id: Pattern


def check_valid_id(any_id: str) -> None: ...


def check_valid_synset_id(synset_id: str) -> None: ...


def check_valid_sense_id(sense_id: str) -> None: ...


def check_valid_sense_id_for_target(sense_id: str, target_id: str) -> None: ...


lex_file_nums: Dict[str, int]
ss_types: Dict[PartOfSpeech, int]
ss_types_reverse: Dict[int, PartOfSpeech]
sense_id_lex_id: Pattern[str]


def gen_lex_id(entry: Entry, sense: Sense) -> int: ...


def extract_lex_id(sense_key: str) -> int: ...


def get_head_word(wn: WordnetModel, sense: Sense) -> Tuple[str, str] | None: ...


def make_sense_key(wn: WordnetModel, entry: Entry, sense: Sense) -> str: ...


def equal_pos(pos1: PartOfSpeech, pos2: PartOfSpeech) -> bool: ...


def check_symmetry_synset(wn: WordnetModel, synset: Synset) -> None: ...


def check_symmetry_sense(wn: WordnetModel, sense: Sense) -> None: ...


def check_symmetry(wn: WordnetModel) -> None: ...


def check_transitive_synset(wn: WordnetModel, synset: Synset) -> None: ...


def check_transitive(wn: WordnetModel) -> None: ...


def check_no_loops(wn: WordnetModel) -> None: ...


def check_no_domain_loops(wn: WordnetModel) -> None: ...


def check_entry_keys(wn: Incomplete) -> None: ...


def check_entry_sense_duplicates(entry: Entry) -> None: ...


def check_entries(wn: WordnetModel) -> None: ...


def check_senseid_duplicates(wn: WordnetModel) -> None: ...


def check_sense(wn: WordnetModel, sense: Sense) -> None: ...


def check_sense_relations(wn: WordnetModel, sense: Sense) -> None: ...


def check_sense_verbframes(sense: Sense) -> None: ...


def check_senses(wn: WordnetModel) -> None: ...


def check_members(wn: WordnetModel, synset: Synset) -> None: ...


def check_synset_relations(wn: WordnetModel, synset: Synset) -> None: ...


def check_instances(wn: WordnetModel) -> None: ...


def check_ili(synset: Synset) -> None: ...


def check_synset(wn: WordnetModel, synset: Synset) -> None: ...


def check_synsets(wn: WordnetModel) -> None: ...


def main(wn: WordnetModel) -> None: ...
