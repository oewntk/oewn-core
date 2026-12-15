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

    def is_symmetric(self) -> bool: ...

    def accepts_pos(self) -> Optional[str]: ...

    def inverse(self) -> Optional[SynsetRelType]: ...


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

    def inverse_key(self) -> Optional[str]: ...

    def is_symmetric(self) -> bool: ...

    def allows_synset_target(self) -> bool: ...

    def accepts_pos(self) -> Optional[str]: ...

    def inverse(self) -> Optional[SenseRelType]: ...

    def to_canonical(self) -> Tuple[bool, SenseRelType]: ...


SYNSET_RELATION_INVERSE_ONLY: set[SynsetRelType]
SENSE_RELATION_HAS_INVERSE_KEY: set[SenseRelType]
