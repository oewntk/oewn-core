"""
WordNet model validation
This is validation of model's semantics
This validation does not validate XML form (use an XML validator)

Author: John McCrae <john@mccr.ae> for original code
Author: Bernard Bou <1313ou@gmail.com> for rewrite and revamp
"""
#  Copyright (c) 2024-2026.
#  Creative Commons 4 for original code
#  GPL3 for rewrite

import argparse
import re
import sys
from collections import defaultdict
from typing import Dict, Set, Pattern

from oewn_core.wordnet import Entry, Synset, Sense, PartOfSpeech, WordnetModel
from validate import valid_lemma, valid_head, ValidationError

valid_adv_sense_id: Pattern = re.compile(fr'^{valid_lemma}%4:([0-9]{{2}}):[0-9]{{2}}:{valid_head}:[0-9]{{0,2}}$')

def check_adv(wn: WordnetModel) -> Dict[str, Set[str]]:
    result = defaultdict(set)
    for sense in wn.senses:
        m = valid_adv_sense_id.match(sense.id)
        if m:
            g = str(m.group(1))
            synset = wn.synset_resolver[sense.synsetid]
            print(f"{sense.id} {sense.synsetid} {g} -> {synset.lex_name}" )
            result[g].add(synset.lex_name)
    return result

def main(wn: WordnetModel) -> None:
    d = check_adv(wn)
    print(d)


if __name__ == "__main__":
    arg_parser: argparse.ArgumentParser = argparse.ArgumentParser(description="load from yaml and save")
    arg_parser.add_argument('--pickle', action='store_true', default=False, help='use pickle')
    arg_parser.add_argument('in_dir', type=str, help='from-dir for yaml/pickle')
    arg_parser.add_argument('pickled', type=str, nargs='?', default='oewn.pickle', help='from-pickle')
    arg_parser.add_argument('--do_not_break_on_error', action='store_true', default=False, help='do not break on error')
    arg_parser.add_argument('--skip_symmetry', action='store_true', default=False, help='drop symmetry tests')
    args: argparse.Namespace = arg_parser.parse_args()
    do_not_break_on_error: bool = args.do_not_break_on_error
    skip_symmetry: bool = args.skip_symmetry


    def get_wn() -> WordnetModel:
        if args.pickle:
            from oewn_core.deserialize import load as pickle_load
            return pickle_load(args.in_dir, args.pickled)  # , extend=True
        from oewn_core.wordnet_fromyaml import load as yaml_load
        return yaml_load(args.in_dir)  # , extend=True


    _wn: WordnetModel = get_wn()
    try:
        main(_wn)
        print("No adv validity issues")
    except ValidationError as ve:
        print(ve, file=sys.stderr)
