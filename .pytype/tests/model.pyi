import os
import sys
from typing import List
from oewn_core.deserialize import load
from oewn_core.wordnet import WordnetModel, Sense, Entry

data_home = os.environ['OEWN_HOME']

wn: WordnetModel
sorted_entries: List[Entry]
sorted_senses: List[Sense]
