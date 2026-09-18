# (generated with --quick)

import argparse
import oewn_core.wordnet
import sys
import time
import yaml
from typing import Optional

Sense: type[oewn_core.wordnet.Sense]
WordnetModel: type[oewn_core.wordnet.WordnetModel]
duration: float
end_time: float
start_time: float

def inject_syntagnet_to_model(wn: oewn_core.wordnet.WordnetModel, syntagnet: str, two_ways: bool = ...) -> tuple[int, int]: ...
def load_and_inject(in_dir: str, syntagnet: str, pickled: Optional[str] = ...) -> oewn_core.wordnet.WordnetModel: ...
def main() -> None: ...
def make_sensekeys(wn: oewn_core.wordnet.WordnetModel) -> set[str]: ...
