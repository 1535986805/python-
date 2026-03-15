import plotly.express as px

from die import Die

die_1 = Die()
die_2 = Die(10)
results = []

for roll_number in range(50000):
    result = die_1.roll() + die_2.roll()
    results.append(result)

frequencies = []
max_num_side = die_1.num_side + die_2.num_side
poss_results = range(2,max_num_side+1)
for value in poss_results:
    frequency = results.count(value)
    frequencies.append(frequency)

print(frequencies)

#对结果进行可视化
title = '两个六面骰子投掷1000次结果'
labels = {'x':'result', 'y':'freqiency of result'}
fig = px.bar(x = poss_results, y = frequencies, title = title, labels = labels)
#进一步定制图形
fig.update_layout(xaxis_dtick = 1)  
fig.write_html('dice_visual_d6d10.html')