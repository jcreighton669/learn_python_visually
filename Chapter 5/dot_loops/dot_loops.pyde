size(800, 400)
background('#004477')
noStroke()
noFill()

noStroke()
fill('#FF0000')
rect(395, 0, 10, height)
rect(495, 0, 10, height)

for i in range(20, width, 20):
    fill('#0099FF')
    circle(i, 75, 10)
    
for i in range(20, width, 20):
    
    if red(get(i, 150)) == 255:
        break
    
    fill('#FF9900')
    circle(i, 150, 10)
    
for i in range(20, width, 20):
    
    if red(get(i, 225)) == 255:
        continue
    
    fill('#00FF00')
    circle(i, 225, 10)
    
