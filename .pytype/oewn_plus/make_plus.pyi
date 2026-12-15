import argparse
import os
import sys
import time
from types import NoneType
from typing import List, Dict, Tuple
from oewn_core.wordnet import WordnetModel, Entry, Sense, Synset
from oewn_core.wordnet_fromyaml import load_entries, load_synsets
from oewn_core.wordnet_toyaml import save

lex_file_nums: Dict[str, int]


def analyze_intersect(wn: WordnetModel, entries: List[Entry], synsets: List[Synset]) -> NoneType: ...


def analyze_relations(entries: List[Entry], synsets: List[Synset]) -> NoneType: ...


def analyze(wn: WordnetModel, entries: List[Entry], synsets: List[Synset]) -> NoneType: ...


def merge_entry(old_entry: Entry, new_entry: Entry) -> Never: ...


def merge_synset(old_synset: Synset, new_synset: Synset) -> Never: ...


def merge_entries(wn: WordnetModel, entries: List[Entry]) -> WordnetModel: ...


def merge_synsets(wn: WordnetModel, synsets: List[Synset]) -> WordnetModel: ...


def make_sensekey(lemma: str, pos: str, lex_name: str, idx: int) -> str: ...


def handle_orphans(synsets: List[Synset], entries: List[Entry], member_resolver: Dict[Tuple[str, str], Entry], entry_resolver: Dict[Tuple[str, str, str | NoneType], Entry]) -> NoneType: ...


def merge(wn: WordnetModel, entries: List[Entry], member_resolver: Dict[Tuple[str, str], Entry], synsets: List[Synset]) -> WordnetModel: ...


def run(wn: WordnetModel, oenn_dir: str, out_dir: str) -> WordnetModel: ...


def main() -> WordnetModel: ...
