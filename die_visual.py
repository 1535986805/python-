import plotly.express as px

from die import Die

die = Die()
results = []

for roll_number in range(1000):
    result = die.roll()
    results.append(result)

frequencies = []
poss_results = range(1,die.num_side+1)
for value in poss_results:
    frequency = results.count(value)
    frequencies.append(frequency)

print(frequencies)

#对结果进行可视化
title = '六面骰子投掷1000次结果'
labels = {'x':'result', 'y':'freqiency of result'}
fig = px.bar(x = poss_results, y = frequencies, title = title, labels = labels)
fig.show()