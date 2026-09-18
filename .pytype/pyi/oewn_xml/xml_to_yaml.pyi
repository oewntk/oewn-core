# (generated with --quick)

import argparse
import oewn_core.wordnet
import sys
import time

duration: float
end_time: float
start_time: float

def load(home: str, extend: bool = ..., resolve: bool = ..., verbose: bool = ...) -> oewn_core.wordnet.WordnetModel: ...
def main() -> None: ...
def save(wn: oewn_core.wordnet.WordnetModel, home: str) -> None: ...
def xml1_to_yaml(in_file, out_dir) -> None: ...
