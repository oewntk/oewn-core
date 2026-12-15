from typing import Literal
from _typeshed import Incomplete

from typing import Dict, List, Any, Optional, Tuple
import yaml
from oewn_core.ids import is_sense_key, is_synset_id
from oewn_core.wordnet import (
    WordnetModel,
    Entry,
    Sense,
    Synset,
    Example,
)

az: Literal['abcdefghijklmnopqrstuvwxyz'] = 'abcdefghijklmnopqrstuvwxyz'
check_resolved: Literal[False] = False


def entry_to_yaml(entry: Incomplete, sense_resolver: Optional[Dict[str, Sense]] = None, synset_resolver: Optional[Dict[str, Synset]] = None) -> Dict[str, Any]: ...


def sense_to_yaml(sense: Incomplete, sense_resolver: Optional[Dict[str, Sense]] = None, synset_resolver: Optional[Dict[str, Synset]] = None) -> Dict[str, Any]: ...


def synset_to_yaml(synset: Incomplete, synset_resolver: Optional[Dict[str, Synset]] = None, sense_resolver: Optional[Dict[str, Sense]] = None, member_resolver: Optional[Dict[Tuple[str, str], Entry]] = None) -> Dict[str, Any]: ...


def sense_relations_to_yaml(sense: Sense, sense_resolver: Optional[Dict[str, Sense]] = None, synset_resolver: Optional[Dict[str, Synset]] = None) -> Dict[str, List[str]]: ...


def synset_relations_to_yaml(synset: Synset, synset_resolver: Optional[Dict[str, Synset]] = None, sense_resolver: Optional[Dict[str, Sense]] = None) -> Dict[str, List[str]]: ...


def example_to_yaml(example: str | Example) -> Dict[str, str] | str: ...


def save_entries(wn: WordnetModel, home: str, verbose: Optional[bool] = False) -> None: ...


def save_plus_entries(wn: WordnetModel, home: str, verbose: Optional[bool] = False) -> None: ...


def save_synsets(wn: WordnetModel, home: str, verbose: Optional[bool] = False) -> None: ...


def save_verbframes(wn: WordnetModel, home: str, verbose: Optional[bool] = False) -> None: ...


def save(wn: WordnetModel, home: str, verbose: Optional[bool] = False) -> None: ...
