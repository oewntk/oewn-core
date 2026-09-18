# (generated with --quick)

import oewn_core.wordnet
import os
import sys

Entry: type[oewn_core.wordnet.Entry]
Sense: type[oewn_core.wordnet.Sense]
WordnetModel: type[oewn_core.wordnet.WordnetModel]
data_home: str
sorted_entries: list[oewn_core.wordnet.Entry]
sorted_senses: list[oewn_core.wordnet.Sense]
wn: oewn_core.wordnet.WordnetModel

def load(home: str, file = ..., extend: bool = ..., resolve: bool = ..., verbose: bool = ...) -> oewn_core.wordnet.WordnetModel: ...
