
scale = {"A", "B", "C", "D", "E", "F", "G", "A", "B", "C", "D", "E", "F", "G", "A", "B", "C", "D", "E", "F", "G", "A", "B", "C", "D", "E", "F", "G", "A", "B", "C", "D", "E", "F", "G", "A", "B", "C", "D", "E", "F", "G", "A", "B", "C", "D", "E", "F", "G",}
position = 0
chord = {1, 3, 5}
step = position + 1
half = position + .5

maj = (1, 3, 5)
min = (1, 3 - half, 5)
sixth = (1, 3, 5, 6)
seventh = (1, 3, 5, 7)



A_SCALE = {"A<maj>", "B<min>", "#::C<min>", "D<maj>", "E<maj>", "#::F<min>", "#::G<dim>"}
B_SCALE = {"B<maj>", "#::C<min>", "#::D<min>", "E<maj>", "#::F<maj>", "#::G<min>", "#::A<dim>>"}
C_SCALE = {"C<maj>", "D<min>", "E<min>", "F<maj>", "G<maj>", "A<min>", "B<dim>"}
D_SCALE = {"D<maj>", "E<min>", "#::F<min>", "G<maj>", "A<min>", "B<min>", "#::C<dim>"}
E_SCALE = {"E<maj>", "#::F<min>", "#::G<min>", "A<maj>", "B<maj>", "#::C<min>", "#::D<dim>"}
F_SCALE = {"F<maj>", "G<min>", "A<min>", "_::B<maj>", "C<maj>", "D<min>", "E<min>"}

SCALE = range(1, 55)
print(SCALE)
print(SCALE[0])
print(len(SCALE))


import spacy
import nltk 
import nltk
import re
phrase = "Im have a drink."
tokens = nltk.word_tokenize(phrase)
parts = nltk.pos_tag(tokens)
match = (item[1] for item in parts)
pattern  = ("DT", any(["NN", "VBP", "JJ"]), any(["DT", "NN", "VBJ"]))
if match in pattern:
    print("True")
print(parts)
# pattern = None

# match pattern:
#     case 