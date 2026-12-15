import argparse
import sys
import time
from typing import Dict, Any, Set, Tuple, Optional
import yaml
from oewn_core.wordnet import WordnetModel, Sense


def make_sensekeys(wn: WordnetModel) -> Set[str]: ...


def inject_syntagnet_to_model(wn: WordnetModel, syntagnet: str, two_ways: bool = True) -> Tuple[int, int]: ...


def load_and_inject(in_dir: str, syntagnet: str, pickled: Optional[str] = None) -> WordnetModel: ...


def main() -> None: ...
