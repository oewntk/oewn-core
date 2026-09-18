# (generated with --quick)

import oewn_core.wordnet
import oewn_validate.validate
import unittest
from typing import Union

Synset: type[oewn_core.wordnet.Synset]
ValidationError: type[oewn_validate.validate.ValidationError]
wn: oewn_core.wordnet.WordnetModel

class TransitiveTestCase(unittest.case.TestCase):
    def test_transitive(self) -> None: ...

def check_transitive_synset(wn: oewn_core.wordnet.WordnetModel, synset: oewn_core.wordnet.Synset) -> None: ...
def dump(s: Union[oewn_core.wordnet.Sense, oewn_core.wordnet.Synset]) -> None: ...
