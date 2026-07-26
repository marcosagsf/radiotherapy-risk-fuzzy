# Dimensioning D5
# Fuzzy Logic (TSK/Sugeno) that computes the final
# Prospective Risk Tendency Indicator (PRTI) from the total
# human reliability uncertainty (UHR) and technological
# reliability uncertainty (UTR) produced by D4.
#
# Inputs : UHR (%) and UTR (%) from D4
# Output : PRTI (%)
#
# Requires: pip install setuptools==80.9.0 simpful

from simpful import *

dh = float(input("Enter the total Uncertainty of Human Reliability       UHR (%): "))
dm = float(input("Enter the total Uncertainty of Technological Reliability UTR (%): "))

FS = FuzzySystem()

# Universe of discourse: Human Reliability (Uch)
uch1 = FuzzySet(function=Triangular_MF(a=0, b=0,   c=100), term='Uch_Low')
uch2 = FuzzySet(function=Triangular_MF(a=0, b=100, c=100), term='Uch_High')
lv1 = LinguisticVariable([uch1, uch2],
                          concept='Uncertainty of Human Reliability (Uch)',
                          universe_of_discourse=[0, 100])
FS.add_linguistic_variable('Uch', lv1)

# Universe of discourse: Technological Reliability (Ume)
um1 = FuzzySet(function=Triangular_MF(a=0, b=0,   c=100), term='Ume_Low')
um2 = FuzzySet(function=Triangular_MF(a=0, b=100, c=100), term='Ume_High')
lv2 = LinguisticVariable([um1, um2],
                          concept='Uncertainty of Technological Reliability (Ume)',
                          universe_of_discourse=[0, 100])
FS.add_linguistic_variable('Ume', lv2)

# Consequent functions (TSK linear outputs)
FS.set_output_function("PRB1", "(2*Uch + Ume) / 3")
FS.set_output_function("PRB2", "((2*Uch + Ume) / 3) + 5")
FS.set_output_function("PRB3", "((2*Uch + Ume) / 3) + 10")
FS.set_crisp_output_value("PRB4", 100)

# Rule base (4 rules covering all combinations of low/high for 2 inputs)
FS.add_rules([
    'IF (Uch IS Uch_Low)  AND (Ume IS Ume_Low)  THEN (RISCO IS PRB1)',
    'IF (Uch IS Uch_Low)  AND (Ume IS Ume_High) THEN (RISCO IS PRB2)',
    'IF (Uch IS Uch_High) AND (Ume IS Ume_Low)  THEN (RISCO IS PRB3)',
    'IF (Uch IS Uch_High) AND (Ume IS Ume_High) THEN (RISCO IS PRB4)',
])

FS.set_variable('Uch', dh)
FS.set_variable('Ume', dm)

result = FS.Sugeno_inference(["RISCO"])
print(f"\nProspective Risk Tendency Indicator (PRTI): {round(result['RISCO'], 2)} %")
