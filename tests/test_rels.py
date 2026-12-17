import unittest

from oewn_core.rels import SenseRelType, SENSE_RELATION_HAS_INVERSE_KEY


class RelsTestCase(unittest.TestCase):

    def test_inverse_key(self):
        self.assertEqual(SenseRelType.Pertainym.inverse_key(), "is_pertainym_of")
        self.assertEqual(SenseRelType.Agent.inverse_key(), "is_agent_of")
        self.assertEqual(SenseRelType.Event.inverse_key(), "is_event_of")
        # the ones that already have an inverse name keep it
        self.assertEqual(SenseRelType.DomainTopic.inverse_key(), "has_domain_topic")
        self.assertEqual(SenseRelType.DomainRegion.inverse_key(), "has_domain_region")
        self.assertEqual(SenseRelType.Exemplifies.inverse_key(), "is_exemplified_by")

    def test_symmetric_rel(self):
        # a symmetric relation is its own inverse
        for rel in [SenseRelType.Antonym, SenseRelType.Derivation, SenseRelType.Similar, SenseRelType.Also, SenseRelType.Collocation]:
            self.assertEqual(rel.inverse_key(), None)
            self.assertFalse(rel in SENSE_RELATION_HAS_INVERSE_KEY)

    def test_uniqueness(self):
        # every key is distinct
        keys = set(map(lambda r: r.inverse_key(), SENSE_RELATION_HAS_INVERSE_KEY))
        self.assertEqual(len(keys), len(SENSE_RELATION_HAS_INVERSE_KEY))


if __name__ == '__main__':
    unittest.main()
