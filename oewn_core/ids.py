#!/usr/bin/python3

"""
WordNet ID recognition

Author: Bernard Bou <1313ou@gmail.com> for rewrite and revamp
"""

import re

SYNSET_ID_RE = r"\d{8}-[nvarse]"
synset_id_regex: re.Pattern = re.compile(rf"^{SYNSET_ID_RE}$")

BASE_LEMMA_CHARS_RE = r"a-zA-Z\u00C0-\u00D6\u00D8-\u00F60-9\-+.,:!/'"
LEMMA_CHARS_RE = rf"{BASE_LEMMA_CHARS_RE} "
ESC_LEMMA_CHARS_RE = rf"{BASE_LEMMA_CHARS_RE}_"
LEMMA_RE = rf"[{LEMMA_CHARS_RE}]+"
SENSEKEY_RE = (
    rf"(?!{SYNSET_ID_RE}$)"
    rf"[{ESC_LEMMA_CHARS_RE}]+%\d+:\d+:\d+:[{ESC_LEMMA_CHARS_RE}]*:\d*"
)
sense_key_regex: re.Pattern = re.compile(rf"^{SENSEKEY_RE}$")


def is_sense_key(an_id: str) -> bool:
    return re.fullmatch(sense_key_regex, an_id) is not None


def is_synset_id(an_id: str) -> bool:
    return re.fullmatch(synset_id_regex, an_id) is not None
