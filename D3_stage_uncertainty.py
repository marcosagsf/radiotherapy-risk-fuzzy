# Dimensioning D3
# Fuzzy Logic (TSK/Sugeno) for uncertainty of human or technological reliability
# per functional stage (Simulation, Planning, Treatment).
#
# Run this script 6 times, once per fuzzy system:
#   UHR: FzSH (Simulation Human), FzPH (Planning Human), FzTH (Treatment Human)
#   UTR: FzST (Simulation Tech),  FzPT (Planning Tech),  FzTT (Treatment Tech)
#
# Each run receives the three Uefs values (%) for the FR, DB, and MSv functions
# of the chosen stage/reliability combination.
#
# Requires: pip install setuptools==80.9.0 simpful

from simpful import *

up = float(input("Enter Uefs for FR  barrier function (m=1 or m=2), in %: "))
ut = float(input("Enter Uefs for DB  barrier function (m=3 or m=4), in %: "))
us = float(input("Enter Uefs for MSv barrier function (m=5 or m=6), in %: "))

FS = FuzzySystem()

# Universe of discourse: FR (Uph)
upb = FuzzySet(function=Triangular_MF(a=0, b=0, c=80),          term='low')
upa = FuzzySet(function=Trapezoidal_MF(a=0, b=80, c=100, d=100), term='high')
lv1 = LinguisticVariable([upb, upa],
                          concept='Uncertainty of FR reliability (Uph)',
                          universe_of_discourse=[0, 100])
FS.add_linguistic_variable('Uph', lv1)

# Universe of discourse: DB (Uth)
utb = FuzzySet(function=Triangular_MF(a=0, b=0, c=80),          term='low')
uta = FuzzySet(function=Trapezoidal_MF(a=0, b=80, c=100, d=100), term='high')
lv2 = LinguisticVariable([utb, uta],
                          concept='Uncertainty of DB reliability (Uth)',
                          universe_of_discourse=[0, 100])
FS.add_linguistic_variable('Uth', lv2)

# Universe of discourse: MSv (Ush)
usb = FuzzySet(function=Triangular_MF(a=0, b=0, c=80),          term='low')
usa = FuzzySet(function=Trapezoidal_MF(a=0, b=80, c=100, d=100), term='high')
lv3 = LinguisticVariable([usb, usa],
                          concept='Uncertainty of MSv reliability (Ush)',
                          universe_of_discourse=[0, 100])
FS.add_linguistic_variable('Ush', lv3)

# Consequent functions (TSK linear outputs)
FS.set_output_function("PRB1", "(3*Uph + Uth + 0.5*Ush) / 4.5")
FS.set_output_function("PRB2", "((3*Uph + Uth + 0.5*Ush) / 4.5) + 1")
FS.set_output_function("PRB3", "((3*Uph + Uth + 0.5*Ush) / 4.5) + 2")
FS.set_output_function("PRB4", "((3*Uph + Uth + 0.5*Ush) / 4.5) + 3")
FS.set_output_function("PRB5", "((3*Uph + Uth + 0.5*Ush) / 4.5) + 4")
FS.set_output_function("PRB6", "((3*Uph + Uth + 0.5*Ush) / 4.5) + 5")
FS.set_output_function("PRB7", "((3*Uph + Uth + 0.5*Ush) / 4.5) + 6")
FS.set_crisp_output_value("PRB8", 100)

# Rule base (8 rules covering all combinations of low/high for 3 inputs)
FS.add_rules([
    'IF (Uph IS low)  AND (Uth IS low)  AND (Ush IS low)  THEN (RISCO IS PRB1)',
    'IF (Uph IS low)  AND (Uth IS low)  AND (Ush IS high) THEN (RISCO IS PRB2)',
    'IF (Uph IS low)  AND (Uth IS high) AND (Ush IS low)  THEN (RISCO IS PRB3)',
    'IF (Uph IS low)  AND (Uth IS high) AND (Ush IS high) THEN (RISCO IS PRB4)',
    'IF (Uph IS high) AND (Uth IS low)  AND (Ush IS low)  THEN (RISCO IS PRB5)',
    'IF (Uph IS high) AND (Uth IS low)  AND (Ush IS high) THEN (RISCO IS PRB6)',
    'IF (Uph IS high) AND (Uth IS high) AND (Ush IS low)  THEN (RISCO IS PRB7)',
    'IF (Uph IS high) OR  (Uth IS high) OR  (Ush IS high) THEN (RISCO IS PRB8)',
])

FS.set_variable('Uph', up)
FS.set_variable('Uth', ut)
FS.set_variable('Ush', us)

result = FS.Sugeno_inference(["RISCO"])
print(f"\nUncertainty of Human or Technological Reliability (UHR or UTR): {round(result['RISCO'], 2)} %")
