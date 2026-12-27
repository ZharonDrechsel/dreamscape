from . import vocabulary as vocab


def normalize(tokens:list):
    normalized = []

    for word in tokens:
        term = word.strip('?.,!')
        tri = {term[i:i+3] for i in range(len(term)-2)}
        bi = {term[i:i+2] for i in range(len(term)-1)}

        normalized_word = None

        # TRIGRAMS
        for key, grams_list in vocab.TRIGRAMS.items():
            vocab_grams = set(grams_list)
            matches = len(tri & vocab_grams)
            score = matches / len(grams_list)

            if score >= 0.55:
                normalized_word = key
                break

        # ACTIONS (bigrams)
        if normalized_word is None:
            for act, bi_gram in vocab.ACTIONS.items():
                vocab_grams = set(bi_gram)
                matches = len(bi & vocab_grams)
                score = matches / len(bi_gram)

                if score >= 0.75:
                    normalized_word = act
                    break

        # If nothing matched, keep original
        if normalized_word is None:
            normalized.append(word)
        else:
            normalized.append(normalized_word)
    return normalized