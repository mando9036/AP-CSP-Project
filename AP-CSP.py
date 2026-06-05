import math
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

def createPlasticBottle(x, y):
    body = Rect(x-8, y-10, 16, 26, fill='lightSkyBlue', opacity=65, border='white', borderWidth=1)
    neck = Rect(x-4, y-16, 8, 6, fill='lightSkyBlue', opacity=65)
    cap = Rect(x-5, y-19, 10, 3, fill='crimson')
    label = Rect(x-8, y-2, 16, 8, fill='dodgerBlue', opacity=80)
    
    bottle = Group(body, neck, cap, label)
    bottle.centerX = x
    bottle.centerY = y
    return bottle

def createAluminumCan(x, y):
    body = Rect(x-10, y-14, 20, 28, fill='silver', border='darkGray', borderWidth=1, roundness=2)
    topRim = Oval(x, y-14, 20, 4, fill='gray')
    botRim = Oval(x, y+14, 20, 4, fill='gray')
    logo = Circle(x, y, 7, fill='red', opacity=90)
        
    can = Group(body, topRim, botRim, logo)
    can.centerX = x
    can.centerY = y
    return can

def createPlasticBag(x, y):
    bagBody = Polygon(x-14, y-10, x+14, y-10, x+18, y+12, x+8, y+22, x-8, y+22, x-18, y+12, fill='white', opacity=50, border='lightGray')
    leftHandle = Oval(x-8, y-12, 6, 12, fill=None, border='white', borderWidth=2)
    rightHandle = Oval(x+8, y-12, 6, 12, fill=None, border='white', borderWidth=2)
    
    bag = Group(bagBody, leftHandle, rightHandle)
    bag.centerX = x
    bag.centerY = y
    return bag

def spawnTrash():
    if app.state == 'playing':
        xPos = randrange(30, 370)
        yPos = randrange(-150, -30) # Spawns at a random height above the canvas
        trashType = randrange(1, 4) 
        
        if trashType == 1:
            trash = createPlasticBottle(xPos, yPos)
        elif trashType == 2:
            trash = createAluminumCan(xPos, yPos)
        else:
            trash = createPlasticBag(xPos, yPos)
            
        trash.speedY = randrange(3, 6)
        trash.swayWidth = randrange(10, 25)
        trash.swaySpeed = randrange(2, 6) / 100
        trash.startX = xPos
        
        app.trashItems.append(trash)

def adjustHealth(amount):
    app.oceanHealth += amount
    if app.oceanHealth <= 0 and app.state == 'playing':
        app.oceanHealth = 0
        app.state = 'gameover'
    updateDashboard()

def updateDashboard():
    scoreDisplay.value = 'Trash Cleaned: ' + str(app.score)
    healthDisplay.value = 'Ocean Health: ' + str(app.oceanHealth) + '%'
    
    if app.oceanHealth > 50:
        healthDisplay.fill = 'green'
    elif app.oceanHealth > 20:
        healthDisplay.fill = 'orange'
    else:
        healthDisplay.fill = 'red'

def onStep():
    app.stepCounter += 1

    if app.state == 'playing':
        if randrange(1, 100) < 7: 
            spawnTrash()

        for i in range(len(app.trashItems)-1, -1, -1):
            trash = app.trashItems[i]
            
            trash.centerY += trash.speedY
            trash.centerX = trash.startX + (math.sin(app.stepCounter * trash.swaySpeed) * trash.swayWidth)
            trash.rotateAngle += 3 

            if trash.top > 400:
                adjustHealth(-10) 
                trash.visible = False
                app.trashItems.pop(i)

    elif app.state == 'gameover':
        if pollutionOverlay.opacity < 100:
            pollutionOverlay.opacity += 2
        elif blackoutOverlay.opacity < 85:
            blackoutOverlay.opacity += 2
            
        if gameOverTitle.centerY < 170:
            gameOverTitle.centerY += 4
            gameOverSub.centerY += 4
            
        if blackoutOverlay.opacity > 50 and restartPrompt.centerY > 240:
            restartPrompt.centerY -= 5

def onMousePress(mouseX, mouseY):
    if app.state == 'menu':
        if startButton.hits(mouseX, mouseY):
            app.state = 'playing'
            menuGroup.visible = False
            hudGroup.visible = True
            
    elif app.state == 'playing':
        for i in range(len(app.trashItems)-1, -1, -1):
            trash = app.trashItems[i]
            if trash.hits(mouseX, mouseY):
                app.score += 1 
                trash.visible = False
                app.trashItems.pop(i) 
                updateDashboard()
                break

def onKeyPress(key):
    if app.state == 'gameover' and key == 'r':
        for trash in app.trashItems:
            trash.visible = False
        app.trashItems.clear()
        
        app.state = 'playing'
        app.score = 0
        app.oceanHealth = 100
        
        pollutionOverlay.opacity = 0
        blackoutOverlay.opacity = 0
        gameOverTitle.centerY = -50
        gameOverSub.centerY = -10
        restartPrompt.centerY = 450
        
        updateDashboard()