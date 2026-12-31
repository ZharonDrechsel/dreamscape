  def _seperate_clauses(self, text:str):

        print(f"+ received text for analysis:\n----------------------------\n{text}")
        print("\n")
        time.sleep(1)
        

        parts = []
        punct_indices = []
        no_punct_indices = []
        doc = self._nlp(text)
        seen_root_idx = None

        
        time.sleep(1)
        punct_indices = self._evaluate_punct_pattern(text, punct_indices)

        print()
        print("Evaluating for clauses with missing puncturation.")
        print()

        print()
        time.sleep(1)

        headers = ["Current Word", "Current Dep", "Prev Word", "Prev Dep", "Match", "Dependency Check"]
        spacing = max(
            max(len(token.text) for token in doc),
            max(len(h) for h in headers)
        ) + 3

        print("".join(h.ljust(spacing) for h in headers))
        print("---------------------------------------------------------------------------------------")
        for i, word in enumerate(doc):

            current_word = word.text
            previous_token = doc[i - 1]
            prev = doc[i - 1].text if i > 0 else None

            if word.dep_ == "ROOT" and seen_root_idx is None:
                seen_root_idx = word.idx

            no_punct_indices = self._get_pronoun_clause(word, previous_token, no_punct_indices, i, doc, spacing)
            if str(word.dep_) == "nsubj":
                if word.i == 0:
                    continue
                no_punct_indices = self._get_subject_clauses(word, previous_token, no_punct_indices, i, seen_root_idx, doc, spacing)
                # distance = [doc[i +1].dep_ if i + 1 < len(doc) else None, doc[i + 2].dep_ if i + 2 < len(doc) else None ]

                # if seen_root_idx is not None and word.head.idx > seen_root_idx:
                #     if ("conj" in distance and word.head.dep_ =="ROOT") or "ROOT" in distance:
                #         no_punct_indices.append(word.idx)

                #     if word.i > 0 and str(doc[word.i - 1].dep_) == "det":
                #         no_punct_indices.append(doc[word.i - 1].idx)  # split before "The", not before "scenery"

            # print(f"math fo-und at index {i} focr conj check - previous word {current_word}")
            # print(f"next word: {current_word},  token word:  {word.text},  dependency:  {word.dep_}")
            no_punct_indices = self.get_conjunction_clauses(word, previous_token, no_punct_indices, i, doc, spacing)
            no_punct_indices = self.get_mark_clause(word, previous_token, no_punct_indices, i, doc, spacing)
            no_punct_indices = self.get_object_clause(word, previous_token, no_punct_indices, i, doc, spacing)
            # if str(word.dep_) == "conj":
            #     if word.pos_ == "VERB" and word.text[0].isupper() and word.i != 0:
            #         no_punct_indices.append(word.idx)
            #     elif str(doc[word.i+1].dep_) == "nsubj" and str(doc[word.i+1].text.lower()) not in self.subordinates:
            #         no_punct_indices.append(word.idx)


            # if word.dep_ == "mark" and word.text.lower() not in ("that", "whether"):
            #     if word.head.dep_ in ("ROOT", "ccomp", "xcomp", "advcl"):
            #         no_punct_indices.append(word.idx)

            # if word.dep_ == "dobj":
            #     head = word.head
            #     if head.pos_ == "ROOT":
            #         no_punct_indices.append(head.idx)

        

        # print(f"no punctuation indices found:  {no_punct_indices}")   
        # print(f"punctuation indices found:  {punct_indices}" if punct_indices else "no punctuation indices found")                  

        if 0 in punct_indices:
            punct_indices.remove(0)
        if 0 in no_punct_indices:
            no_punct_indices.remove(0)
        all_indices = sorted(set(punct_indices + no_punct_indices))
        final_parts = []
        start = 0
        for idx in all_indices:
            final_parts.append(text[start:idx].strip())
            start = idx
        final_parts.append(text[start:].strip())

        transition_adverbs = {"then", "however", "meanwhile", "thus", "therefore", "nonetheless"}

        for i, part in enumerate(final_parts):
            words = part.split()
            if not words:
                continue
            last_word = words[-1]

            if last_word.lower() in transition_adverbs:
                if i + 1 < len(final_parts):
                    final_parts[i+1] = last_word + " " + final_parts[i+1]
                final_parts[i] = " ".join(words[:-1]).strip()

        # validity-check merge pass (runs after transition-adverb handling)
        leading_conjunctions = {"and", "but", "or", "so"}


        # merged_parts = []
        # merged_sources = []
        # skip_next_prepend = None
        # for part, source in zip(final_parts, part_sources):
        #     words = part.split()
        #     if not words:
        #         continue

        #     if skip_next_prepend:
        #         part = skip_next_prepend + " " + part
        #         skip_next_prepend = None

        #     if source == "inferred" and not self._has_verb_and_subject(part):
        #         if words[0].lower() in leading_conjunctions and len(words) <= 2:
        #             skip_next_prepend = part
        #             continue
        #         elif merged_parts:
        #             merged_parts[-1] = (merged_parts[-1] + " " + part).strip()
        #             continue

        #     merged_parts.append(part)

        # if skip_next_prepend:
        #     merged_parts.append(skip_next_prepend)

        # final_parts = merged_parts
        # merged_parts = []
        # skip_next_prepend = None
        # for part in final_parts:
        #     words = part.split()
        #     if not words:
        #         continue

        #     if skip_next_prepend:
        #         part = skip_next_prepend + " " + part
        #         skip_next_prepend = None

        #     if not self._has_verb_and_subject(part):
        #         if words[0].lower() in leading_conjunctions and len(words) <= 2:
        #             skip_next_prepend = part
        #             continue
        #         elif merged_parts:
        #             merged_parts[-1] = (merged_parts[-1] + " " + part).strip()
        #             continue

        #     merged_parts.append(part)

        # if skip_next_prepend:
        #     merged_parts.append(skip_next_prepend)

        # final_parts = merged_parts



        merged_parts = []
        skip_next_prepend = None
        for idx_pos, part in enumerate(final_parts):
            words = part.split()
            if not words:
                continue

            if skip_next_prepend:
                part = skip_next_prepend + " " + part
                skip_next_prepend = None

            if not self._has_verb_and_subject(part):
                starts_with_conj = words[0].lower() in leading_conjunctions and len(words) <= 2
                # NEW: also hold-and-prepend when this fragment has no subject/verb of its own —
                # treat it as a fronted phrase belonging to what follows, not what came before.
                if starts_with_conj or not merged_parts:
                    skip_next_prepend = part
                    continue
                elif merged_parts:
                    merged_parts[-1] = (merged_parts[-1] + " " + part).strip()
                    continue

            merged_parts.append(part)

        if skip_next_prepend:
            merged_parts.append(skip_next_prepend)

        final_parts = merged_parts
        print(f"final split parts:  {final_parts}")
        return final_parts