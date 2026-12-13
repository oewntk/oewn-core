from enum import StrEnum
from typing import Optional, Tuple


class SynsetRelType(StrEnum):
    Also = "also"
    Attribute = "attribute"
    Causes = "causes"
    DomainRegion = "domain_region"
    DomainTopic = "domain_topic"
    Exemplifies = "exemplifies"
    Entails = "entails"
    HasDomainRegion = "has_domain_region"
    HasDomainTopic = "has_domain_topic"
    IsExemplifiedBy = "is_exemplified_by"
    HoloLocation = "holo_location"
    HoloMember = "holo_member"
    HoloPart = "holo_part"
    HoloPortion = "holo_portion"
    HoloSubstance = "holo_substance"
    Holonym = "holonym"
    Hypernym = "hypernym"
    Hyponym = "hyponym"
    InstanceHypernym = "instance_hypernym"
    InstanceHyponym = "instance_hyponym"
    IsCausedBy = "is_caused_by"
    IsEntailedBy = "is_entailed_by"
    MeroLocation = "mero_location"
    MeroMember = "mero_member"
    MeroPart = "mero_part"
    MeroPortion = "mero_portion"
    MeroSubstance = "mero_substance"
    Meronym = "meronym"
    Similar = "similar"
    Other = "other"
    Feminine = "feminine"
    Masculine = "masculine"

    def is_symmetric(self) -> bool:
        if self == SynsetRelType.Similar:
            return True
        elif self == SynsetRelType.Also:
            return True
        else:
            return False

    def accepts_pos(self) -> Optional[str]:
        if self == SynsetRelType.Also:
            return 'nvars'
        elif self == SynsetRelType.Attribute:
            return 'nas'
        elif self == SynsetRelType.Causes:
            return 'v'
        elif self == SynsetRelType.DomainRegion:
            return 'nvars'
        elif self == SynsetRelType.DomainTopic:
            return 'nvars'
        elif self == SynsetRelType.Exemplifies:
            return 'nvars'
        elif self == SynsetRelType.Entails:
            return 'v'
        elif self == SynsetRelType.HasDomainRegion:
            return 'nvars'
        elif self == SynsetRelType.HasDomainTopic:
            return 'nvars'
        elif self == SynsetRelType.IsExemplifiedBy:
            return 'nvars'
        elif self == SynsetRelType.HoloLocation:
            return 'n'
        elif self == SynsetRelType.HoloMember:
            return 'n'
        elif self == SynsetRelType.HoloPart:
            return 'n'
        elif self == SynsetRelType.HoloPortion:
            return 'n'
        elif self == SynsetRelType.HoloSubstance:
            return 'n'
        elif self == SynsetRelType.Holonym:
            return 'n'
        elif self == SynsetRelType.Hypernym:
            return 'nv'
        elif self == SynsetRelType.Hyponym:
            return 'nv'
        elif self == SynsetRelType.InstanceHypernym:
            return 'n'
        elif self == SynsetRelType.InstanceHyponym:
            return 'n'
        elif self == SynsetRelType.IsCausedBy:
            return 'v'
        elif self == SynsetRelType.IsEntailedBy:
            return 'v'
        elif self == SynsetRelType.MeroLocation:
            return 'n'
        elif self == SynsetRelType.MeroMember:
            return 'n'
        elif self == SynsetRelType.MeroPart:
            return 'n'
        elif self == SynsetRelType.MeroPortion:
            return 'n'
        elif self == SynsetRelType.MeroSubstance:
            return 'n'
        elif self == SynsetRelType.Meronym:
            return 'n'
        elif self == SynsetRelType.Similar:
            return 'vas'
        elif self == SynsetRelType.Feminine:
            return 'n'
        elif self == SynsetRelType.Masculine:
            return 'n'
        elif self == SynsetRelType.Other:
            return 'nvars'
        return None

    def inverse(self) -> Optional[SynsetRelType]:
        if self == SynsetRelType.Also:
            return SynsetRelType.Also
        elif self == SynsetRelType.Attribute:
            return SynsetRelType.Attribute
        elif self == SynsetRelType.Causes:
            return SynsetRelType.IsCausedBy
        elif self == SynsetRelType.DomainRegion:
            return SynsetRelType.HasDomainRegion
        elif self == SynsetRelType.DomainTopic:
            return SynsetRelType.HasDomainTopic
        elif self == SynsetRelType.Exemplifies:
            return SynsetRelType.IsExemplifiedBy
        elif self == SynsetRelType.Entails:
            return SynsetRelType.IsEntailedBy
        elif self == SynsetRelType.HasDomainRegion:
            return SynsetRelType.DomainRegion
        elif self == SynsetRelType.HasDomainTopic:
            return SynsetRelType.DomainTopic
        elif self == SynsetRelType.IsExemplifiedBy:
            return SynsetRelType.Exemplifies
        elif self == SynsetRelType.HoloLocation:
            return SynsetRelType.MeroLocation
        elif self == SynsetRelType.HoloMember:
            return SynsetRelType.MeroMember
        elif self == SynsetRelType.HoloPart:
            return SynsetRelType.MeroPart
        elif self == SynsetRelType.HoloPortion:
            return SynsetRelType.MeroPortion
        elif self == SynsetRelType.HoloSubstance:
            return SynsetRelType.MeroSubstance
        elif self == SynsetRelType.Holonym:
            return SynsetRelType.Meronym
        elif self == SynsetRelType.Hypernym:
            return SynsetRelType.Hyponym
        elif self == SynsetRelType.Hyponym:
            return SynsetRelType.Hypernym
        elif self == SynsetRelType.InstanceHypernym:
            return SynsetRelType.InstanceHyponym
        elif self == SynsetRelType.InstanceHyponym:
            return SynsetRelType.InstanceHypernym
        elif self == SynsetRelType.IsCausedBy:
            return SynsetRelType.Causes
        elif self == SynsetRelType.IsEntailedBy:
            return SynsetRelType.Entails
        elif self == SynsetRelType.MeroLocation:
            return SynsetRelType.HoloLocation
        elif self == SynsetRelType.MeroMember:
            return SynsetRelType.HoloMember
        elif self == SynsetRelType.MeroPart:
            return SynsetRelType.HoloPart
        elif self == SynsetRelType.MeroPortion:
            return SynsetRelType.HoloPortion
        elif self == SynsetRelType.MeroSubstance:
            return SynsetRelType.HoloSubstance
        elif self == SynsetRelType.Meronym:
            return SynsetRelType.Holonym
        elif self == SynsetRelType.Similar:
            return SynsetRelType.Similar
        return None


class SenseRelType(StrEnum):
    Antonym = "antonym"
    Also = "also"
    Participle = "participle"
    Pertainym = "pertainym"
    Derivation = "derivation"
    DomainTopic = "domain_topic"
    HasDomainTopic = "has_domain_topic"
    DomainRegion = "domain_region"
    HasDomainRegion = "has_domain_region"
    Exemplifies = "exemplifies"
    IsExemplifiedBy = "is_exemplified_by"
    Similar = "similar"
    Collocation = "collocation"
    Other = "other"

    Agent = "agent"
    Material = "material"
    Event = "event"
    Instrument = "instrument"
    Location = "location"
    ByMeansOf = "by_means_of"
    Undergoer = "undergoer"
    Property = "property"
    Result = "result"
    State = "state"
    Uses = "uses"
    Destination = "destination"
    BodyPart = "body_part"
    Vehicle = "vehicle"

    # The YAML key under which a sense lists the senses that have this relation to it:
    # the existing inverse name where there is one (`has_domain_topic`, `is_exemplified_by`),
    # else `is_<relation>_of` (`is_pertainym_of`).
    # None` for the symmetric relations, which are written on both senses.
    def inverse_key(self) -> Optional[str]:
        if self == SenseRelType.Participle:
            return "is_participle_of"
        elif self == SenseRelType.Pertainym:
            return "is_pertainym_of"
        elif self == SenseRelType.DomainTopic:
            return "has_domain_topic"
        elif self == SenseRelType.DomainRegion:
            return "has_domain_region"
        elif self == SenseRelType.Exemplifies:
            return "is_exemplified_by"
        elif self == SenseRelType.Other:
            return "is_other_of"
        elif self == SenseRelType.Agent:
            return "is_agent_of"
        elif self == SenseRelType.Material:
            return "is_material_of"
        elif self == SenseRelType.Event:
            return "is_event_of"
        elif self == SenseRelType.Instrument:
            return "is_instrument_of"
        elif self == SenseRelType.Location:
            return "is_location_of"
        elif self == SenseRelType.ByMeansOf:
            return "is_by_means_of_of"
        elif self == SenseRelType.Undergoer:
            return "is_undergoer_of"
        elif self == SenseRelType.Property:
            return "is_property_of"
        elif self == SenseRelType.Result:
            return "is_result_of"
        elif self == SenseRelType.State:
            return "is_state_of"
        elif self == SenseRelType.Uses:
            return "is_uses_of"
        elif self == SenseRelType.Destination:
            return "is_destination_of"
        elif self == SenseRelType.BodyPart:
            return "is_body_part_of"
        elif self == SenseRelType.Vehicle:
            return "is_vehicle_of"
        return None

    def is_symmetric(self) -> bool:
        return True if self in [SenseRelType.Antonym, SenseRelType.Similar, SenseRelType.Also, SenseRelType.Collocation, SenseRelType.Derivation] else False

    # Whether this relation is marked "sense-synset" in the GWA spec - i.e.
    # its target may be a bare synset rather than a specific sense.
    def allows_synset_target(self) -> bool:
        return True if self in [SenseRelType.DomainTopic, SenseRelType.DomainRegion, SenseRelType.Exemplifies, SenseRelType.Other] else False

    def accepts_pos(self) -> Optional[str]:
        if self == SenseRelType.Antonym:
            return 'nvars'
        elif self == SenseRelType.Also:
            return 'nvars'
        elif self == SenseRelType.Participle:
            return 'as'
        elif self == SenseRelType.Pertainym:
            return 'ars'
        elif self == SenseRelType.Derivation:
            return 'nvars'
        elif self == SenseRelType.DomainTopic:
            return 'nvars'
        elif self == SenseRelType.HasDomainTopic:
            return 'nvars'
        elif self == SenseRelType.DomainRegion:
            return 'nvars'
        elif self == SenseRelType.HasDomainRegion:
            return 'nvars'
        elif self == SenseRelType.Exemplifies:
            return 'nvars'
        elif self == SenseRelType.IsExemplifiedBy:
            return 'nvars'
        elif self == SenseRelType.Similar:
            return 'vas'
        elif self == SenseRelType.Collocation:
            return 'nvars'
        elif self == SenseRelType.Other:
            return 'nvars'
        elif self == SenseRelType.Agent:
            return 'nv'
        elif self == SenseRelType.Material:
            return 'nv'
        elif self == SenseRelType.Event:
            return 'nv'
        elif self == SenseRelType.Instrument:
            return 'nv'
        elif self == SenseRelType.Location:
            return 'nv'
        elif self == SenseRelType.ByMeansOf:
            return 'nv'
        elif self == SenseRelType.Undergoer:
            return 'nv'
        elif self == SenseRelType.Property:
            return 'nv'
        elif self == SenseRelType.Result:
            return 'nv'
        elif self == SenseRelType.State:
            return 'nv'
        elif self == SenseRelType.Uses:
            return 'nv'
        elif self == SenseRelType.Destination:
            return 'nv'
        elif self == SenseRelType.BodyPart:
            return 'nv'
        elif self == SenseRelType.Vehicle:
            return 'nv'
        return None

    # Get the inverse of the relation, for relations that are not directly stored
    def inverse(self) -> Optional[SenseRelType]:
        if self == SenseRelType.Antonym:
            return SenseRelType.Antonym
        elif self == SenseRelType.Also:
            return SenseRelType.Also
        elif self == SenseRelType.DomainTopic:
            return SenseRelType.HasDomainTopic
        elif self == SenseRelType.HasDomainTopic:
            return SenseRelType.DomainTopic
        elif self == SenseRelType.DomainRegion:
            return SenseRelType.HasDomainRegion
        elif self == SenseRelType.HasDomainRegion:
            return SenseRelType.DomainRegion
        elif self == SenseRelType.Exemplifies:
            return SenseRelType.IsExemplifiedBy
        elif self == SenseRelType.IsExemplifiedBy:
            return SenseRelType.Exemplifies
        elif self == SenseRelType.Similar:
            return SenseRelType.Similar
        elif self == SenseRelType.Collocation:
            return SenseRelType.Collocation
        return None

    # Whether this relation
    # - is stored as-is on the source sense (`true`), or
    # - must instead be stored as its canonical inverse with source/target swapped (`false`)
    # the OEWN format only persists a subset of relation kinds.
    def to_canonical(self) -> Tuple[bool, SenseRelType]:
        if self == SenseRelType.HasDomainTopic:
            return False, SenseRelType.DomainTopic
        elif self == SenseRelType.HasDomainRegion:
            return False, SenseRelType.DomainRegion
        elif self == SenseRelType.IsExemplifiedBy:
            return False, SenseRelType.Exemplifies
        else:
            return True, self


# The relation types that are never stored as such (`hyponym`, `holo_member`, ...):
# each is the inverse of one that is.
# They can still be written in the YAML of the `separate` names layout, see `Synset.inverse_rel_targets`.
SYNSET_RELATION_INVERSE_ONLY: set[SynsetRelType] = {
    SynsetRelType.HasDomainRegion,
    SynsetRelType.HasDomainTopic,
    SynsetRelType.HoloLocation,
    SynsetRelType.HoloMember,
    SynsetRelType.HoloPart,
    SynsetRelType.HoloPortion,
    SynsetRelType.HoloSubstance,
    SynsetRelType.Holonym,
    SynsetRelType.Hyponym,
    SynsetRelType.InstanceHyponym,
    SynsetRelType.IsCausedBy,
    SynsetRelType.IsEntailedBy,
    SynsetRelType.IsExemplifiedBy, }

# The sense relations that are not their own inverse. In the YAML of the `separate`
# names layout the sense a relation points at lists the senses that have it under the
# key `inverse_key()` gives.
SENSE_RELATION_HAS_INVERSE_KEY = {
    SenseRelType.Participle,
    SenseRelType.Pertainym,
    SenseRelType.DomainTopic,
    SenseRelType.DomainRegion,
    SenseRelType.Exemplifies,
    SenseRelType.Other,
    SenseRelType.Agent,
    SenseRelType.Material,
    SenseRelType.Event,
    SenseRelType.Instrument,
    SenseRelType.Location,
    SenseRelType.ByMeansOf,
    SenseRelType.Undergoer,
    SenseRelType.Property,
    SenseRelType.Result,
    SenseRelType.State,
    SenseRelType.Uses,
    SenseRelType.Destination,
    SenseRelType.BodyPart,
    SenseRelType.Vehicle}
