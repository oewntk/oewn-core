from _typeshed import Incomplete

from collections import defaultdict
from enum import StrEnum, Enum
from typing import Any, Optional, Tuple, List, Dict, Generator, Union
from oewn_core.ids import is_sense_key, is_synset_id


class Entry:
    discriminant: str | None
    forms: list[str]
    lemma: str
    pos: str
    pronunciations: list[Pronunciation]
    senses: list[Sense]

    def __init__(self, lemma: Incomplete, pos: Incomplete, discriminant: Incomplete) -> None: ...

    def __str__(self) -> str: ...

    def __repr__(self) -> str: ...

    @property
    def key(self) -> Tuple[str, str, str | None]: ...

    @property
    def mkey(self) -> Tuple[str, str]: ...

    @property
    def sensekeys(self) -> List[str]: ...

    @property
    def synsetids(self) -> List[str]: ...

    @property
    def nvare(self) -> str: ...


class Sense:
    adjposition: str | None
    entry: Entry
    examples: list[str]
    id: str
    relations: list[Sense.Relation]
    resolved_synset: Synset | None
    synsetid: str
    verbframeids: list[str] | None

    def __init__(self, senseid: Incomplete, entry: Incomplete, synsetid: Incomplete, adjposition: Incomplete = None) -> None: ...

    def __str__(self) -> str: ...

    def __repr__(self) -> str: ...

    def __getstate__(self) -> Dict[str, Any]: ...

    def __setstate__(self, state: Incomplete) -> None: ...

    class Relation:
        class Type(StrEnum):
            ANTONYM = 'antonym'
            ALSO = 'also'
            PARTICIPLE = 'participle'
            PERTAINYM = 'pertainym'
            IS_PERTAINYM_OF = 'is_pertainym_of'
            DERIVATION = 'derivation'
            DOMAIN_TOPIC = 'domain_topic'
            HAS_DOMAIN_TOPIC = 'has_domain_topic'
            DOMAIN_REGION = 'domain_region'
            HAS_DOMAIN_REGION = 'has_domain_region'
            EXEMPLIFIES = 'exemplifies'
            IS_EXEMPLIFIED_BY = 'is_exemplified_by'
            SIMILAR = 'similar'
            COLLOCATION = 'collocation'
            OTHER = 'other'

        inverses: Dict[Type, Type]

        class OtherType(StrEnum):
            AGENT = 'agent'
            IS_AGENT_OF = 'is_agent_of'
            MATERIAL = 'material'
            EVENT = 'event'
            IS_EVENT_OF = 'is_event_of'
            INSTRUMENT = 'instrument'
            LOCATION = 'location'
            BY_MEANS_OF = 'by_means_of'
            UNDERGOER = 'undergoer'
            PROPERTY = 'property'
            RESULT = 'result'
            STATE = 'state'
            USES = 'uses'
            DESTINATION = 'destination'
            BODY_PART = 'body_part'
            VEHICLE = 'vehicle'

        other_inverses: Dict[OtherType, OtherType]
        other_type: bool
        relation_type: str
        resolved_target: Sense | Synset | None
        target: str

        def __init__(self, target: Incomplete, relation_type: Incomplete, other_type: Incomplete = False) -> None: ...

        def __str__(self) -> str: ...

        def __repr__(self) -> str: ...

        def __getstate__(self) -> dict[str, Any]: ...

        def __setstate__(self, state: Incomplete) -> None: ...


class Synset:
    definitions: list[str]
    examples: list[Example | str]
    id: str
    ili: str | None
    ili_definition: str | None
    lex_name: str
    members: list[str]
    pos: str
    relations: list[Synset.Relation]
    resolved_members: list[Entry] | None
    source: str | None
    usages: list[str]
    wikidata: str | None

    def __init__(self, synsetid: Incomplete, pos: Incomplete, members: Incomplete, lex_name: Incomplete) -> None: ...

    def __str__(self) -> str: ...

    def __repr__(self) -> str: ...

    def __getstate__(self) -> Dict[str, Any]: ...

    def __setstate__(self, state: Incomplete) -> None: ...

    @property
    def nvare(self) -> str: ...

    class Relation:
        class Type(StrEnum):
            ALSO = 'also'
            ATTRIBUTE = 'attribute'
            CAUSES = 'causes'
            DOMAIN_REGION = 'domain_region'
            DOMAIN_TOPIC = 'domain_topic'
            EXEMPLIFIES = 'exemplifies'
            ENTAILS = 'entails'
            HAS_DOMAIN_REGION = 'has_domain_region'
            HAS_DOMAIN_TOPIC = 'has_domain_topic'
            IS_EXEMPLIFIED_BY = 'is_exemplified_by'
            HOLO_LOCATION = 'holo_location'
            HOLO_MEMBER = 'holo_member'
            HOLO_PART = 'holo_part'
            HOLO_PORTION = 'holo_portion'
            HOLO_SUBSTANCE = 'holo_substance'
            HOLONYM = 'holonym'
            HYPERNYM = 'hypernym'
            HYPONYM = 'hyponym'
            INSTANCE_HYPERNYM = 'instance_hypernym'
            INSTANCE_HYPONYM = 'instance_hyponym'
            IS_CAUSED_BY = 'is_caused_by'
            IS_ENTAILED_BY = 'is_entailed_by'
            MERO_LOCATION = 'mero_location'
            MERO_MEMBER = 'mero_member'
            MERO_PART = 'mero_part'
            MERO_PORTION = 'mero_portion'
            MERO_SUBSTANCE = 'mero_substance'
            MERONYM = 'meronym'
            SIMILAR = 'similar'
            OTHER = 'other'
            ANTONYM = 'antonym'

        inverses: Dict[Type, Type]
        relation_type: str
        resolved_target: Sense | Synset | None
        target: str

        def __init__(self, target: Incomplete, relation_type: Incomplete) -> None: ...

        def __str__(self) -> str: ...

        def __repr__(self) -> str: ...

        def __getstate__(self) -> dict[str, Any]: ...

        def __setstate__(self, state: Incomplete) -> None: ...


class Pronunciation:
    value: str
    variety: str | None

    def __init__(self, value: Incomplete, variety: Incomplete = None) -> None: ...


class Example:
    source: str | None
    text: str

    def __init__(self, text: Incomplete, source: Incomplete = None) -> None: ...


class VerbFrame:
    id: str
    verbframe: str

    def __init__(self, fid: Incomplete, verbframe: Incomplete) -> None: ...


class PartOfSpeech(Enum):
    NOUN = 'n'
    VERB = 'v'
    ADJECTIVE = 'a'
    ADVERB = 'r'
    ADJECTIVE_SATELLITE = 's'
    NAME = 'e'


class WordnetModel:
    email: str
    entries: list[Entry]
    extended: bool
    id: str
    label: str
    language: str
    license: str
    member_resolver: dict[tuple[str, str], Entry]
    sense_resolver: dict[str, Sense]
    synset_resolver: dict[str, Synset]
    synsets: list[Synset]
    url: str
    verbframes: list[VerbFrame]
    version: str

    def __init__(self, lexicon_id: Incomplete, label: Incomplete, language: Incomplete, email: Incomplete, wnlicense: Incomplete, version: Incomplete, url: Incomplete) -> None: ...

    def __str__(self) -> str: ...

    def info(self) -> str: ...

    def info_relations(self) -> str: ...

    @property
    def entry_resolver(self) -> Dict[Tuple[str, str, str | None], Entry]: ...

    @property
    def entries_resolver_by_lemma_pos(self) -> Dict[Tuple[str, str], List['Entry']]: ...

    @property
    def entries_resolver_by_lemma(self) -> Dict[str, List['Entry']]: ...

    @property
    def senses(self) -> Generator[Sense, None, None]: ...

    @property
    def sense_relations(self) -> Generator[Sense.Relation, None, None]: ...

    @property
    def synset_relations(self) -> Generator[Synset.Relation, None, None]: ...

    @property
    def synset_members(self) -> Generator[Tuple[str, str, str], None, None]: ...

    @property
    def verbframe_resolver(self) -> Dict[str, str]: ...

    def extend(self) -> None: ...

    def extend_sense_relations(self, sense: Sense) -> None: ...

    def extend_synset_relations(self, synset: Synset) -> None: ...

    def resolve_target(self, target: str) -> Sense | Synset: ...

    def resolve_target_as_synset(self, target: str) -> Synset: ...

    def resolve_target_as_sense(self, target: str) -> Sense: ...

    def resolve(self) -> None: ...

    def stale(self) -> None: ...
