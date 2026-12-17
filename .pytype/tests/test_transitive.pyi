import unittest
from oewn_core.wordnet import Synset
from oewn_validate.validate import check_transitive_synset, ValidationError
from tests.model import wn
from tests.utils import dump


class TransitiveTestCase(unittest.TestCase):
    def test_transitive(self) -> None: ...
