from _typeshed import Incomplete

import argparse
import pickle
import sys
import time
from oewn_core.wordnet import WordnetModel


def load_pickle(home: str, file: Incomplete = 'wn.pickle') -> WordnetModel: ...


def load(home: str, file: Incomplete = 'oewn.pickle', extend: bool = False, resolve: bool = False, verbose: bool = False) -> WordnetModel: ...


def test(wn: Incomplete, out_dir: Incomplete) -> None: ...


def main() -> WordnetModel: ...
