# Dimensioning D4
# Fuzzy Logic (TSK/Sugeno) that aggregates the three stage-level uncertainties
# (from D3) into a single total uncertainty value.
#
# Run this script twice:
#   - Once with UHRp, UHRt, UHRs  →  total UHR
#   - Once with UTRp, UTRt, UTRs  →  total UTR
#
# Input ordering: up = Planning, ut = Treatment, us = Simulation
#
# Requires: pip install setuptools==80.9.0 simpful

from simpful import *

up = float(input("Enter UHR or UTR for Planning   stage (%), from D3: "))
ut = float(input("Enter UHR or UTR for Treatment  stage (%), from D3: "))
us = float(input("Enter UHR or UTR for Simulation stage (%), from D3: "))

FS = FuzzySystem()

# Universe of discourse: Planning (Uph)
upb = FuzzySet(function=Triangular_MF(a=0, b=0, c=80),          term='low')
upa = FuzzySet(function=Trapezoidal_MF(a=0, b=80, c=100, d=100), term='high')
lv1 = LinguisticVariable([upb, upa],
                          concept='Uncertainty of Planning reliability (Uph)',
                          universe_of_discourse=[0, 100])
FS.add_linguistic_variable('Uph', lv1)

# Universe of discourse: Treatment (Uth)
utb = FuzzySet(function=Triangular_MF(a=0, b=0, c=80),          term='low')
uta = FuzzySet(function=Trapezoidal_MF(a=0, b=80, c=100, d=100), term='high')
lv2 = LinguisticVariable([utb, uta],
                          concept='Uncertainty of Treatment reliability (Uth)',
                          universe_of_discourse=[0, 100])
FS.add_linguistic_variable('Uth', lv2)

# Universe of discourse: Simulation (Ush)
usb = FuzzySet(function=Triangular_MF(a=0, b=0, c=80),          term='low')
usa = FuzzySet(function=Trapezoidal_MF(a=0, b=80, c=100, d=100), term='high')
lv3 = LinguisticVariable([usb, usa],
                          concept='Uncertainty of Simulation reliability (Ush)',
                          universe_of_discourse=[0, 100])
FS.add_linguistic_variable('Ush', lv3)

# Consequent functions (TSK linear outputs) — same weights as D3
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
print(f"\nTotal Uncertainty of Human or Technological Reliability (UHR or UTR): {round(result['RISCO'], 2)} %")
