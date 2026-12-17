import unittest

from oewn_core.ids import is_sense_key, is_synset_id

synset_id1 = "01234567-n"
synset_id2 = "01234567-e"

sense_key1 = "try%2:00:01::"
sense_key2 = "shakespeare%1:00:00::"


class IdsTestCase(unittest.TestCase):

    def test_valid_synset_id(self):
        for synset_id in [synset_id1, synset_id2]:
            self.assertEqual(is_synset_id(synset_id), True)  # add assertion here

    def test_valid_sense_key(self):
        for sense_key in [sense_key1, sense_key2]:
            self.assertEqual(is_sense_key(sense_key), True)  # add assertion here

    def test_invalid_synset_id(self):
        for synset_id in [sense_key1, sense_key2]:
            self.assertEqual(is_synset_id(synset_id), False)  # add assertion here

    def test_invalid_sense_key(self):
        for sense_key in [synset_id1, synset_id2]:
            self.assertEqual(is_sense_key(sense_key), False)  # add assertion here


if __name__ == '__main__':
    unittest.main()
