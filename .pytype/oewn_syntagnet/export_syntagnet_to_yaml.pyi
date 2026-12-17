import argparse
import sys
import time
from typing import Dict, List, Any, Optional
import yaml
from oewn_core.wordnet import WordnetModel, Sense, Entry
from oewn_syntagnet.inject_syntagnet import load_and_inject


def sense_relations_to_yaml(sense: Sense) -> List[str]: ...


def sense_to_yaml(sense: Sense) -> Optional[Dict[str, Any]]: ...


def entry_to_yaml(entry: Entry) -> Optional[Dict[str, Any]]: ...


def save_entries(wn: WordnetModel, home: str) -> None: ...


def save(wn: WordnetModel, home: str) -> None: ...


def main() -> None: ...
