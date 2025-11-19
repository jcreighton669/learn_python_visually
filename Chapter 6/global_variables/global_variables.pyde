y = 1

def setup():
    y = 0
    size(500, 500)
    noFill()
    stroke('#FFFFFF')
    strokeWeight(3)
    
def draw():
    global y
    y += 1
    background('#004477')
    circle(height/2, y, 50)
    
    if frameCount % 100 == 0:
        saveFrame()
        
    square(10, 10, 100)
