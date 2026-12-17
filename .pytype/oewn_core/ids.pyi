from typing import Literal

import re

SYNSET_ID_RE: Literal['\\d{8}-[nvarse]'] = r"\d{8}-[nvarse]"
synset_id_regex: re.Pattern
BASE_LEMMA_CHARS_RE: Literal['a-zA-Z\\u00C0-\\u00D6\\u00D8-\\u00F60-9\\-+.,:!/\''] = r"a-zA-Z\u00C0-\u00D6\u00D8-\u00F60-9\-+.,:!/'"
LEMMA_CHARS_RE: LiteralString
ESC_LEMMA_CHARS_RE: LiteralString
LEMMA_RE: LiteralString
SENSEKEY_RE: LiteralString
sense_key_regex: re.Pattern


def is_sense_key(an_id: str) -> bool: ...


def is_synset_id(an_id: str) -> bool: ...
