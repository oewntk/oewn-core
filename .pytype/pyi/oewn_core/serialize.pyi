# (generated with --quick)

import argparse
import oewn_core.wordnet
import pickle
import sys
import time

WordnetModel: type[oewn_core.wordnet.WordnetModel]
duration: float
end_time: float
start_time: float

def load(home: str, extend: bool = ..., resolve: bool = ..., verbose: bool = ...) -> oewn_core.wordnet.WordnetModel: ...
def main() -> oewn_core.wordnet.WordnetModel: ...
def save_pickle(wn: oewn_core.wordnet.WordnetModel, path: str, file: str = ..., verbose: bool = ...) -> None: ...
def test(out_dir, verbose: bool = ...) -> None: ...
