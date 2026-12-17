from _typeshed import Incomplete

import argparse
import os
import sys
from glob import glob
from typing import Dict, Any, List, TypeVar
import yaml

AnyStr = TypeVar('AnyStr', str, bytes)


def augment_yaml_files(out_dir: Incomplete, incoming: Dict[str, Any], files: List[str]) -> None: ...


def main() -> None: ...
