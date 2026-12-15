from typing import Literal

import unittest
from oewn_core.ids import is_sense_key, is_synset_id

synset_id1: Literal['01234567-n'] = "01234567-n"
synset_id2: Literal['01234567-e'] = "01234567-e"
sense_key1: Literal['try%2:00:01::'] = "try%2:00:01::"
sense_key2: Literal['shakespeare%1:00:00::'] = "shakespeare%1:00:00::"


class IdsTestCase(unittest.TestCase):
    def test_valid_synset_id(self) -> None: ...

    def test_valid_sense_key(self) -> None: ...

    def test_invalid_synset_id(self) -> None: ...

    def test_invalid_sense_key(self) -> None: ...
