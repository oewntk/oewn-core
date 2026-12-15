from _typeshed import Incomplete

import argparse
import pickle
import sys
import time
from oewn_core.wordnet import WordnetModel
from oewn_core.wordnet_fromyaml import load


def save_pickle(wn: WordnetModel, path: str, file: str = 'wn.pickle', verbose: bool = False) -> None: ...


def main() -> WordnetModel: ...


def test(out_dir: Incomplete, verbose: bool = False) -> None: ...
