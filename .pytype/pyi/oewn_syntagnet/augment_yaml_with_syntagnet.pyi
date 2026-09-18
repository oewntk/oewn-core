# (generated with --quick)

import argparse
import os
import sys
import yaml
from typing import Any, Optional, TypeVar, Union

AnyStr = TypeVar('AnyStr', str, bytes)

def _deep_augment(base: dict, incoming: dict, level: int) -> dict: ...
def augment_yaml_files(out_dir, incoming: dict[str, Any], files: list[str]) -> None: ...
def glob(pathname: AnyStr, *, root_dir: Optional[Union[bytes, str, os.PathLike[Union[bytes, str]]]] = ..., dir_fd: Optional[int] = ..., recursive: bool = ..., include_hidden: bool = ...) -> list[AnyStr]: ...
def main() -> None: ...
