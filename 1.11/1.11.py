cp = 50000000
birth_rate = (86400 / 10)
death_rate = (86400 / 20)
immigration_rate = (86400 / 30)
population = cp + (birth_rate - death_rate + immigration_rate) * 365
print(population)