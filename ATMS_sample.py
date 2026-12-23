# ATMS Python Implementation
# R. Shekhar
# CS152 - Lesson 8.1

import itertools

################ Data Type Definitions ###################

# Define a datatype to represent a logical literal
class Literal:
    def __init__(self,name='',description=''):
        self.name = name
        self.description = description

    def __repr__(self):
        return self.__str__()

    def __str__(self):
        return self.name

# Define a datatype to represent a horn clause
class HornClause:
    def __init__(self,conclusion,premise):
        self.premise = frozenset(premise)
        self.conclusion = conclusion

    def __eq__(self,other):
        return (self.premise == other.premise) and (self.conclusion == other.conclusion)

    def __hash__(self):
        return hash((self.premise,self.conclusion))

    def __repr__(self):
         return self.__str__()

    def __str__(self):
        if not self.premise:
            return self.conclusion.__str__()
        else:
            return self.conclusion.__str__() + u" \u21D0 " + u" \u2227 ".join("%s" % s.__str__() for s in self.premise)

################ Test Knowledge Base ###################

# Define the literals that will be used for inference
bronchitis = Literal('bronchitis')
influenza = Literal('influenza')
smokes = Literal('smokes')
coughing = Literal('coughing')
wheezing = Literal('wheezing')
fever = Literal('fever')
infection = Literal('infection')
sore_throat = Literal('sore_throat')
nonsmoker = Literal('nonsmoker')
dyspnea = Literal('dyspnea')
asthma = Literal('asthma')
false = Literal('false')



# Define the assumables
assumables_set = {influenza,infection,smokes,nonsmoker}

# Define the KB (atomic clauses can be represented with an empty premise)
KB = {HornClause(bronchitis,[influenza]),
      HornClause(bronchitis,[smokes]),
      HornClause(coughing,[bronchitis]),
      HornClause(wheezing,[bronchitis]),
      HornClause(fever,[influenza]),
      HornClause(fever,[infection]),
      HornClause(sore_throat,[influenza]),
      HornClause(false,[smokes,nonsmoker]),
      HornClause(dyspnea,[influenza,smokes])#,
      HornClause(fever,[]), # Atomic clause
      }

################ ATMS Implementation ###################

# store the goal clauses in a separate set
goal_clauses = {c for c in KB if c.conclusion == false}
# Duplicate the KB for later manipulation
all_clauses = KB.copy()

# Define the assumables list that will be updated on each iteration of ATMS
C = {a:{frozenset([a])} for a in assumables_set}

# Iterate until we reach a fixed point (cannot infer anything more)
while True:
    # Find all the clauses we can infer (i.e. those whose premise are in the list of inferred literals C)
    inferred_clauses = {c for c in all_clauses if c.premise.issubset(C)}
    #Exit if we cannot infer anything more
    if not inferred_clauses: break
    # Loop over all clauses inferred those symbols inferred up to this point
    for clause in inferred_clauses:
            # Remove the clause from the list of all clauses
            all_clauses.remove(clause)
            # If this is the first time the conclusion has been drawn, initialize it.
            if clause.conclusion not in C: C[clause.conclusion] = set()
            # If the premise of the clause is empty, we don't need to find any combination of assumable sets
            if clause.premise:
                assumable_set = {frozenset(C[u]) for u in clause.premise}
                assumable_combos = {frozenset.union(*u) for u in itertools.product(*assumable_set)}
            else: assumable_combos = {frozenset()}

            # Optimizations
            # 1. Check if any of the assumables superset those already in the list itself or already recorded for this literal and remove them
            assumable_combos = {a for a in assumable_combos if not any (a > b for b in assumable_combos)}
            assumable_combos = {a for a in assumable_combos if not any (a > b for b in C[clause.conclusion])}
            # 2. Check if any subset has already been falsified by the goal clauses, and remove them
            assumable_combos = {a for a in assumable_combos if clause.conclusion is false or not any (a >= b.premise for b in goal_clauses)}
            # 3. Check if any of the assumables sets are a subset those already on the list and modify the list (a more minimal explanation has been found, so can replace the one already there)
            C[clause.conclusion].difference_update({a for a in C[clause.conclusion] if any (a > b for b in assumable_combos)})

            if assumable_combos: C[clause.conclusion].update(assumable_combos)

# Print out the minimal explanations for each clause
print("====ATMS Results====")
print("Assumables: " + str(assumables_set) + "\n")
print("KB: " + str(KB) + "\n")
given_literals = {c for c in KB if not c.premise}
if given_literals: print("Literals given directly from KB: " + str(given_literals) + "\n")
explanable_literals = [c for c in C if c != false and c not in assumables_set and C[c]]
max_len = max([len(l.name) for l in explanable_literals])
print("-------Minimal Explanations-------")

if false in C: max_len = max(max_len,len("conflicts"))
for c in explanable_literals:
    print("{1:<{0}}: {2}".format(max_len,c.name,", ".join(["{" + u" \u2227 ".join([str(x) for x in t]) + "}" for t in C[c]]) + "."))

if false in C: print("\n{1:<{0}}: {2}".format(max_len,"conflicts", ",".join(["{" + u" \u2227 ".join([str(x) for x in t]) + "}" for t in C[false]]) + "."))