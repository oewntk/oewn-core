# (generated with --quick)

import collections
import enum
from typing import Annotated, Any, ClassVar, Generator, Literal, Optional, Union

Enum: type[enum.Enum]
StrEnum: type[enum.StrEnum]
defaultdict: type[collections.defaultdict]
ignored_symmetric_sense_relations: set[Sense.Relation.Type]
ignored_symmetric_synset_relations: set[Synset.Relation.Type]

class Entry:
    __doc__: str
    discriminant: Optional[str]
    forms: list[str]
    key: Annotated[tuple[str, str, Optional[str]], 'property']
    lemma: str
    mkey: Annotated[tuple[str, str], 'property']
    nvar: Annotated[str, 'property']
    pos: str
    pronunciations: list[Pronunciation]
    sensekeys: Annotated[list[str], 'property']
    senses: list[Sense]
    synsetids: Annotated[list[str], 'property']
    def __init__(self, lemma, pos, discriminant) -> None: ...
    def __repr__(self) -> str: ...
    def __str__(self) -> str: ...

class Example:
    __doc__: str
    source: Optional[str]
    text: str
    def __init__(self, text, source = ...) -> None: ...

class PartOfSpeech(enum.Enum):
    ADJECTIVE: Literal['a']
    ADJECTIVE_SATELLITE: Literal['s']
    ADVERB: Literal['r']
    NOUN: Literal['n']
    VERB: Literal['v']
    NAME: Literal['e']
    __doc__: ClassVar[str]

class Pronunciation:
    __doc__: str
    value: str
    variety: Optional[str]
    def __init__(self, value, variety = ...) -> None: ...

class Sense:
    class Relation:
        class OtherType(enum.StrEnum):
            AGENT: str
            BODY_PART: str
            BY_MEANS_OF: str
            DESTINATION: str
            EVENT: str
            INSTRUMENT: str
            LOCATION: str
            MATERIAL: str
            PROPERTY: str
            RESULT: str
            STATE: str
            UNDERGOER: str
            USES: str
            VEHICLE: str
        class Type(enum.StrEnum):
            ALSO: str
            ANTONYM: str
            COLLOCATION: str
            DERIVATION: str
            DOMAIN_REGION: str
            DOMAIN_TOPIC: str
            EXEMPLIFIES: str
            HAS_DOMAIN_REGION: str
            HAS_DOMAIN_TOPIC: str
            IS_EXEMPLIFIED_BY: str
            OTHER: str
            PARTICIPLE: str
            PERTAINYM: str
            SIMILAR: str
        __doc__: str
        inverses: dict[Sense.Relation.Type, Sense.Relation.Type]
        other_type: bool
        relation_type: str
        resolved_target: Optional[Sense]
        target: str
        def __getstate__(self) -> dict[str, Any]: ...
        def __init__(self, target, relation_type, other_type = ...) -> None: ...
        def __repr__(self) -> str: ...
        def __setstate__(self, state) -> None: ...
        def __str__(self) -> str: ...
    __doc__: str
    adjposition: Optional[str]
    entry: Entry
    examples: list[str]
    id: str
    relations: list[Sense.Relation]
    resolved_synset: Optional[Synset]
    synsetid: str
    verbframeids: Optional[list[str]]
    def __getstate__(self) -> dict[str, Any]: ...
    def __init__(self, senseid, entry, synsetid, adjposition = ...) -> None: ...
    def __repr__(self) -> str: ...
    def __setstate__(self, state) -> None: ...
    def __str__(self) -> str: ...

class Synset:
    class Relation:
        class Type(enum.StrEnum):
            AGENT: str
            ALSO: str
            ANTONYM: str
            ATTRIBUTE: str
            BE_IN_STATE: str
            CAUSES: str
            CLASSIFIED_BY: str
            CLASSIFIES: str
            CO_AGENT_INSTRUMENT: str
            CO_AGENT_PATIENT: str
            CO_AGENT_RESULT: str
            CO_INSTRUMENT_AGENT: str
            CO_INSTRUMENT_PATIENT: str
            CO_INSTRUMENT_RESULT: str
            CO_PATIENT_AGENT: str
            CO_PATIENT_INSTRUMENT: str
            CO_RESULT_AGENT: str
            CO_RESULT_INSTRUMENT: str
            CO_ROLE: str
            DIRECTION: str
            DOMAIN_REGION: str
            DOMAIN_TOPIC: str
            ENTAILS: str
            EQ_SYNONYM: str
            EXEMPLIFIES: str
            HAS_DOMAIN_REGION: str
            HAS_DOMAIN_TOPIC: str
            HOLONYM: str
            HOLO_LOCATION: str
            HOLO_MEMBER: str
            HOLO_PART: str
            HOLO_PORTION: str
            HOLO_SUBSTANCE: str
            HYPERNYM: str
            HYPONYM: str
            INSTANCE_HYPERNYM: str
            INSTANCE_HYPONYM: str
            INSTRUMENT: str
            INVOLVED: str
            INVOLVED_AGENT: str
            INVOLVED_DIRECTION: str
            INVOLVED_INSTRUMENT: str
            INVOLVED_LOCATION: str
            INVOLVED_PATIENT: str
            INVOLVED_RESULT: str
            INVOLVED_SOURCE_DIRECTION: str
            INVOLVED_TARGET_DIRECTION: str
            IN_MANNER: str
            IS_CAUSED_BY: str
            IS_ENTAILED_BY: str
            IS_EXEMPLIFIED_BY: str
            IS_SUBEVENT_OF: str
            LOCATION: str
            MANNER_OF: str
            MERONYM: str
            MERO_LOCATION: str
            MERO_MEMBER: str
            MERO_PART: str
            MERO_PORTION: str
            MERO_SUBSTANCE: str
            OTHER: str
            PATIENT: str
            RESTRICTED_BY: str
            RESTRICTS: str
            RESULT: str
            ROLE: str
            SIMILAR: str
            SOURCE_DIRECTION: str
            STATE_OF: str
            SUBEVENT: str
            TARGET_DIRECTION: str
        __doc__: str
        inverses: dict[Synset.Relation.Type, Synset.Relation.Type]
        relation_type: str
        resolved_target: Optional[Synset]
        target: str
        def __getstate__(self) -> dict[str, Any]: ...
        def __init__(self, target, relation_type) -> None: ...
        def __repr__(self) -> str: ...
        def __setstate__(self, state) -> None: ...
        def __str__(self) -> str: ...
    __doc__: str
    definitions: list[str]
    examples: list[Union[Example, str]]
    id: str
    ili: Optional[str]
    ili_definition: Optional[str]
    lex_name: str
    members: list[str]
    nvar: Annotated[str, 'property']
    pos: str
    relations: list[Synset.Relation]
    resolved_members: Optional[list[Entry]]
    source: Optional[str]
    usages: list[str]
    wikidata: Optional[str]
    def __getstate__(self) -> dict[str, Any]: ...
    def __init__(self, synsetid, pos, members, lex_name) -> None: ...
    def __repr__(self) -> str: ...
    def __setstate__(self, state) -> None: ...
    def __str__(self) -> str: ...

class VerbFrame:
    __doc__: str
    id: str
    verbframe: str
    def __init__(self, fid, verbframe) -> None: ...

class WordnetModel:
    __doc__: str
    email: str
    entries: list[Entry]
    entries_resolver_by_lemma: Annotated[dict[str, list[Entry]], 'property']
    entries_resolver_by_lemma_pos: Annotated[dict[tuple[str, str], list[Entry]], 'property']
    entry_resolver: Annotated[dict[tuple[str, str, Optional[str]], Entry], 'property']
    id: str
    label: str
    language: str
    license: str
    member_resolver: dict[tuple[str, str], Entry]
    sense_relations: Annotated[Generator[Sense.Relation, None, None], 'property']
    sense_resolver: dict[str, Sense]
    senses: Annotated[Generator[Sense, None, None], 'property']
    synset_members: Annotated[Generator[tuple[str, str, str], None, None], 'property']
    synset_relations: Annotated[Generator[Synset.Relation, None, None], 'property']
    synset_resolver: dict[str, Synset]
    synsets: list[Synset]
    url: str
    verbframe_resolver: Annotated[dict[str, str], 'property']
    verbframes: list[VerbFrame]
    version: str
    def __init__(self, lexicon_id, label, language, email, wnlicense, version, url) -> None: ...
    def __str__(self) -> str: ...
    def extend(self) -> None: ...
    def extend_sense_relations(self, sense: Sense) -> None: ...
    def extend_synset_relations(self, synset: Synset) -> None: ...
    def info(self) -> str: ...
    def info_relations(self) -> str: ...
    def resolve(self) -> None: ...
    def stale(self) -> None: ...
