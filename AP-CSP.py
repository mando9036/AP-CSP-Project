app.stepsPerSecond = 30
app.state = 'menu'

app.score = 0
app.oceanHealth = 100
app.trashItems = []
app.stepCounter = 0

Rect(0, 0, 400, 160, fill=gradient('deepSkyBlue', 'lightCyan', start='top'))
Circle(340, 50, 25, fill='gold', opacity=90)