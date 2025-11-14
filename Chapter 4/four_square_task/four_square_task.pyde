size(600, 600)
noFill()
noStroke()

# red quadrant
fill('#FF0000')
rect(width/2, 0, width/2, height/2)

# blue quadrant
fill('#004477')
rect(0, 0, width/2, height/2)

# violet quadrant
fill('#6633FF')
rect(0, height/2, width/2, height/2)

# orange quadrant
fill('#FF9900')
rect(width/2, height/2, width/2, height/2)

x = 400
y = 200
txt = '?'

if x >= width/2 and y <= height/2:
    txt = 'R'
elif x <= width/2 and y <= height/2:
    txt = 'B'
elif x >= width/2 and y >= height/2:
    txt = 'O'
elif x <= width/2 and y >= height/2:
    txt = 'P'

fill('#FFFFFF')
textSize(40)
textAlign(CENTER, CENTER)
text(txt, x, y)
