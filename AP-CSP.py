app.stepsPerSecond = 30
app.state = 'menu'

app.score = 0
app.oceanHealth = 100
app.trashItems = []
app.stepCounter = 0

Rect(0, 0, 400, 160, fill=gradient('deepSkyBlue', 'lightCyan', start='top'))
Circle(340, 50, 25, fill='gold', opacity=90)

BeachLine = Polygon(0, 140, 400, 120, 400, 180, 0, 200, fill='wheat')

oceanWater = Rect(0, 160, 400, 240, fill=gradient('teal', 'darkBlue', start='top'), opacity=85)

menuGroup = Group()
menuBackground = Rect(0, 0, 400, 400, fill='black', opacity=40)
menuTitle = Label("OCEAN RESCUE", 200, 130, size=34, fill='white', bold=True, font='monospace')
menuSubtitle = Label("Combat Marine Pollution", 200, 170, size=16, fill='lightBlue', italic=True)

startButton = Rect(120, 230, 160, 45, fill='seaGreen', border='white', borderWidth=2, roundness=10)
startButtonLabel = Label("START GAME", 200, 252, fill='white', bold=True, size=16)
menuGroup.add(menuBackground, menuTitle, menuSubtitle, startButton, startButtonLabel)

hudGroup = Group()
hudBackground = Rect(10, 10, 380, 40, fill='white', opacity=70, roundness=5)
scoreDisplay = Label('Trash Cleaned: 0', 90, 30, size=15, fill='black', bold=True)
healthDisplay = Label('Ocean Health: 100%', 290, 30, size=15, fill='green', bold=True)
hudGroup.add(hudBackground, scoreDisplay, healthDisplay)
hudGroup.visible = False

pollutionOverlay = Rect(0, 0, 400, 400, fill='darkOliveGreen', opacity=0)
blackoutOverlay = Rect(0, 0, 400, 400, fill='black', opacity=0)
gameOverTitle = Label('GAME OVER', 200, -50, size=45, fill='crimson', bold=True, font='sans-serif')
gameOverSub = Label('The ecosystem has collapsed.', 200, -10, size=18, fill='white', italic=True)
restartPrompt = Label('Press "R" to Replay', 200, 450, size=15, fill='lightGray')

def createPlasticBottle(x):
    body = Rect(-8, -10, 16, 26, fill='lightSkyBlue', opacity=65, border='white', borderWidth=1)
    neck = Rect(-4, -16, 8, 6, fill='lightSkyBlue', opacity=65)
    cap = Rect(-5, -19, 10, 3, fill='crimson')
    label = Rect(-8, -2, 16, 8, fill='dodgerBlue', opacity=80)
    
    bottle = Group(body, neck, cap, label)
    bottle.centerX = x
    bottle.centerY = -25
    return bottle

def createAluminumCan(x):
    # Composite model building a crinkled soda can
    body = Rect(-10, -14, 20, 28, fill='silver', border='darkGray', borderWidth=1, roundness=2)
    topRim = Oval(0, -14, 20, 4, fill='gray')
    botRim = Oval(0, 14, 20, 4, fill='gray')
    logo = Circle(0, 0, 7, fill='red', opacity=90)
    
    can = Group(body, topRim, botRim, logo)
    can.centerX = x
    can.centerY = -25
    return can