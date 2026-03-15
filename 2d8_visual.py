import plotly.express as px

from die import Die

die_1 = Die(8)
die_2 = Die(8)

results = []
frequencies = []
process = range(2,die_1.num_side+die_2.num_side)

for roll_num in range(1000):
    result = die_1.roll()+die_2.roll()
    results.append(result)

for value in range(2,die_1.num_side+die_2.num_side):
    frequency = results.count(value)
    frequencies.append(frequency)

fg = px.bar(x = process, y = frequencies)

fg.show()
