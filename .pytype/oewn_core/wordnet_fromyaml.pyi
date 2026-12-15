import argparse
import sys
import time
from glob import glob
from pathlib import Path
from typing import Any, Tuple, List, Dict, TypeVar
import yaml
from oewn_core.wordnet import WordnetModel, Entry, Sense, Synset, PartOfSpeech, Example, Pronunciation, VerbFrame

AnyStr = TypeVar('AnyStr', str, bytes)


def load_verbframes(home: str) -> List[VerbFrame]: ...


def load_entries(home: str, base: bool = False, verbose: bool = False) -> Tuple[List[Entry], Dict[str, Sense], Dict[Tuple[str, str], Entry]]: ...


def load_synsets(home: str, base: bool = False, verbose: bool = False) -> Tuple[List[Synset], Dict[str, Synset]]: ...


def load_sense(y: Dict[str, Any], entry: Entry) -> Sense: ...


def load_synset(y: Dict[str, Any], synsetid: str, lex_name: str) -> Synset: ...


def load_core(home: str, base: bool = False, verbose: bool = False) -> WordnetModel: ...


def load(home: str, extend: bool = False, resolve: bool = False, base: bool = False, verbose: bool = False) -> WordnetModel: ...


def main() -> WordnetModel: ...
