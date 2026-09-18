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
def save(wn: oewn_core.wordnet.WordnetModel, path) -> None: ...
def yaml_to_xml1(in_dir, out_file) -> None: ...
