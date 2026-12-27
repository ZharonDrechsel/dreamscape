##  emotional modeling
import re
from syntax import Syntax
import vocabulary as vocab
import emotional_state as ems

class DeepStructure:
    def __init__(self, text:str):

        self.content  = text
        self.analyzer = Syntax(self.content, parts_of_speech=vocab.PARTS_OF_SPEECH, semantic_package=vocab.TERM_PACKAGE)
        self.compounds = []
        self.molecules = []
        self.atoms  =  {}
        self.articulations = {}
        self.electrons = 0
        self.orbitals = {}
        self.resonance = {}
        self.structure = {}
        # self.resonance_formula = len(self.atoms) + 



    def _decompose(self):
        print(f"Source -- {__name__} ::  method -- decomopse")
        print("---------------------------------------------")
        compound_structure = self.analyzer._seperate_clauses(text=self.content)
        print(f"compound structure analyzed:  {compound_structure}")
        if not compound_structure:
            print("The molecular structure has disentegrated")
            return


    
        sentence_structures = []
        for compound in compound_structure:
            outer_clause = self.analyzer.get_complex_structure(compound)
            if not outer_clause:
                sentence_structures.append(compound)
            else:
                sentence_structures.append(outer_clause)
        return compound_structure, sentence_structures




    def _semantic_scattering(self):
        if not self.atoms:
            print("the content is missing")
            return

        for content, structure in self.atoms.items():
            if structure is SentencePattern.BEING:
                self._articulate_state(content)




    def _articulate_state(self, text :str):
        text = text.lower()
        elements = ems.RESONANCE_TABLE
        self.syntax  = Syntax(text, parts_of_speech=vocab.PARTS_OF_SPEECH, semantic_package=vocab.TERM_PACKAGE)
        parts = self.syntax.get_parts(text)

        for index, term in enumerate(parts, start = 0):
            if index >=2 and (term in elements or term + 's' in elements): 
                if parts[index -2] == "i" and parts[index - 1] == "am":
                    self.resonance[term]= {}
                    self.resonance[term]["orbitals"] = {}
                    self.resonance[term]['orbitals']["nucleus"] = {}
                    self.resonance[term]['orbitals']["nucleus"]['protons'] = ["am"]
                    self.resonance[term]['orbitals']["nucleus"]['neutrons'] = ["i"]
                    self.resonance[term]['orbitals']['electrons'] = {term : 1}


    def _articulate_expressions(self, text: str):
        print()
        print(f"Source -- {__name__}  Method -- _articulate expression.")

        text = text.lower()

        text = text
        self.syntax  = Syntax(text, parts_of_speech=vocab.PARTS_OF_SPEECH, semantic_package=vocab.TERM_PACKAGE)
        parts = self.syntax.get_parts(text)
        print("getting the articulated expressions......")

        for index, word in enumerate(parts, start = 0):
            print()
            # print(f"checking articulated expressions for word  --  {word}")
            for idx, (key, vmap) in enumerate(ems.wave_map, start = 0):
                # print(f"values to check......\n{vmap}")
                for family, values in vmap.items():
                    if word.lower() in [t.lower() for t in values]:
                        self.resonance[key] = {}
                        self.resonance[key]['orbitals'] = {}
                        self.resonance[key]['orbitals']["nucleus"] = {}
                        self.resonance[key]['orbitals']['electrons'] = {word : 1}
                        




                    # result = next(k for k, v in ems.RESONANCE_TABLE.items() if term in v)



        # for family, (key, value) in enumerate(elements, start = 0)
        #     if key in parts:
        #         index = parts.index(key)
        #         self.articulations
        #     if key in text:
        #         pass
        #     for charge in value:
        #         if charge in text:
        #             pass



from enum import Enum

class SentencePattern(Enum):
    BEING = 1
    LINKING = 2
    TRANSATIVES = 3






class SentenceStructure:
    def __init__(self):

        self.sentenc_patterns = SentencePattern
        self.pattern_map = {}

        self.LINKING_PATTERN = re.compile(
            r"\b("
            r"seem|seemed|seems|seeming|"
            r"appear|appeared|appears|appearing|"
            r"become|became|becomes|becoming|"
            r"remain|remained|remains|remaining|"
            r"feel|felt|feels|feeling|"
            r"look|looked|looks|looking"
            r")\b"
            r"(?:\s+(?:like|that|to\s+be|to\s+have))?",
            re.IGNORECASE
        )


        self.INFORMATIVE_BE_PATTERN = re.compile(
            r"^(?P<prefix>.*?)"
            r"\b(?P<verb>("
            r"i'm|you're|we're|they're|it's|that's|"
            r"am|are|is|was|were|be|been|"
            r"has\s+been|had\s+been|have\s+been|"
            r"is\s+being|are\s+being|was\s+being"
            r"))\b"
            r"(?P<suffix>.*)$",
            re.IGNORECASE
        )


    def _be(self, text : str) -> bool:
        return bool(self.INFORMATIVE_BE_PATTERN.match(text))

    def _linking(self, text : str) -> bool:
        return bool(self.LINKING_PATTERN.search(text))

    def _deconstruct_patterns(self, text: str):
        if self._linking(text):
            self.pattern_map[text] = self.sentenc_patterns.LINKING
            return
        if self._be(text):
            self.pattern_map[text] = self.sentenc_patterns.BEING
            return
        self.syntax  = Syntax(text, parts_of_speech=vocab.PARTS_OF_SPEECH, semantic_package=vocab.TERM_PACKAGE)
        parts = self.syntax.get_parts(text)
        if len(parts) <= 1:
            return
        elif len(parts) > 1 \
            and (parts[0].endswith("ing") \
            or parts[0].endswith("ly") \
            or parts[0] in vocab.conj \
            or parts[0] in vocab.preps):

            return

        self.pattern_map[text] = self.sentenc_patterns.TRANSATIVES
        return


#It seems my balances are low.  Possibly a mistake, but I don't want to take any chances.
if __name__ == '__main__':
    text = "For the month of February, I'd like to see the expense reports only for transportation and groceries. Can you also show me the totals?  I'd like to add them up, if possible. I am happy to calculate them myself."
    complex_structures = []
    print(f"analyzing text:  {text}")
    atomic_strucutre = DeepStructure(text)
    
    print("Decomposing structure..........")
    compounds, base = atomic_strucutre._decompose()
    
    print(base)
    for item in base:
        if isinstance(item, str):
            complex_structures.append(item)
        elif isinstance(item, list):
            for part in item:
                complex_structures.append(part)
        else:
            pass

    patterns = SentenceStructure()
    for content in complex_structures:
        patterns._deconstruct_patterns(content)

    if patterns.pattern_map:
        for phrase, pattern in patterns.pattern_map.items():
            if pattern is SentencePattern.BEING:
                atomic_strucutre._articulate_state(phrase)

    if patterns.pattern_map:
        for phrase, pattrn in patterns.pattern_map.items():
            if pattern is SentencePattern.BEING:
                atomic_strucutre._articulate_expressions(phrase)
    print(atomic_strucutre.resonance)
    print(complex_structures)
    print(patterns.pattern_map)

    