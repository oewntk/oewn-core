# (generated with --quick)

import argparse
import oewn_core.wordnet
import os
import pathlib
import sys
import time
import yaml
from typing import Any, Optional, TypeVar, Union

Entry: type[oewn_core.wordnet.Entry]
Example: type[oewn_core.wordnet.Example]
PartOfSpeech: type[oewn_core.wordnet.PartOfSpeech]
Path: type[pathlib.Path]
Pronunciation: type[oewn_core.wordnet.Pronunciation]
Sense: type[oewn_core.wordnet.Sense]
Synset: type[oewn_core.wordnet.Synset]
VerbFrame: type[oewn_core.wordnet.VerbFrame]
WordnetModel: type[oewn_core.wordnet.WordnetModel]
duration: float
end_time: float
start_time: float

AnyStr = TypeVar('AnyStr', str, bytes)

def glob(pathname: AnyStr, *, root_dir: Optional[Union[bytes, str, os.PathLike[Union[bytes, str]]]] = ..., dir_fd: Optional[int] = ..., recursive: bool = ..., include_hidden: bool = ...) -> list[AnyStr]: ...
def load(home: str, extend: bool = ..., resolve: bool = ..., verbose: bool = ...) -> oewn_core.wordnet.WordnetModel: ...
def load_core(home: str) -> oewn_core.wordnet.WordnetModel: ...
def load_entries(home: str) -> tuple[list[oewn_core.wordnet.Entry], dict[str, oewn_core.wordnet.Sense], dict[tuple[str, str], oewn_core.wordnet.Entry]]: ...
def load_sense(y: dict[str, Any], entry: oewn_core.wordnet.Entry) -> oewn_core.wordnet.Sense: ...
def load_synset(y: dict[str, Any], synsetid: str, lex_name: str) -> oewn_core.wordnet.Synset: ...
def load_synsets(home: str) -> tuple[list[oewn_core.wordnet.Synset], dict[str, oewn_core.wordnet.Synset]]: ...
def load_verbframes(home: str) -> list[oewn_core.wordnet.VerbFrame]: ...
def main() -> oewn_core.wordnet.WordnetModel: ...
