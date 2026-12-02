import matplotlib.pyplot as plt

Days = ['MON', 'TUES', 'WED', 'TH', 'FRI', 'SAT', 'SUN']
My_Score = ['16', '20', '39', '44', '60', '79', '99']

plt.plot(My_Score, Days)
plt.show

plt.plot(My_Score, Days)
plt.title('My Flappy Bird Score Tracker')
plt.xlabel('Score')
plt.ylabel('Days of Week')
plt.grid(True)
plt.ylim(0, 10)
plt.show()

plt.plot(My_Score, Days, color = 'red', marker = 'd', linestyle = '--', linewidth = 2)
plt.title('My Flappy Bird Score Tracker')
plt.xlabel('Score')
plt.ylabel('Days of Week')
plt.grid(True)
plt.ylim(0, 10)
plt.show()

plt.bar(My_Score, Days, color = 'blue')
plt.title('My Flappy Bird Bar Chart')
plt.xlabel('Score')
plt.ylabel('Days of the Week')
plt.ylim(0,10)
plt.show()