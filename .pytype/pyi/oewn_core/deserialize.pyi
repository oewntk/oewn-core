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

def load(home: str, file = ..., extend: bool = ..., resolve: bool = ..., verbose: bool = ...) -> oewn_core.wordnet.WordnetModel: ...
def load_pickle(path: str, file = ...) -> oewn_core.wordnet.WordnetModel: ...
def main() -> oewn_core.wordnet.WordnetModel: ...
def test(wn, out_dir) -> None: ...
