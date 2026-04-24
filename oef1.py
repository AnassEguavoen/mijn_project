temperaturen = []
for i in range(1, 8):
    temperatuur = int(input(f"temperatuur dag {i}:  ")) 
    temperaturen.append(temperatuur)
gemiddelde = sum(temperaturen) / len(temperaturen)
maximum = max(temperaturen)
minimum = min(temperaturen)
dagen_boven_gem = [getal for getal in temperaturen if getal > gemiddelde]

print(f"Gemiddelde temperatuur: {gemiddelde:.1f}°C")
print(f"Hoogste: {maximum}°C")
print(f"Laagste {minimum}°C")
print(f"Aantal dagen boven gemideld: {len(dagen_boven_gem)}")