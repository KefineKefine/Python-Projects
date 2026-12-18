import pygame, random, math

pygame.init()

#WIDTH: int = 1140
#HEIGHT: int = 680

WIDTH: int = 570
HEIGHT: int = 340

screen = pygame.display.set_mode((WIDTH, HEIGHT))
run = True

particles = {
    "pink":[],
    "yellow":[],
    "purple":[],
    "lime":[],
#    "pink":[],
#    "cyan":[],
}

ap = [] # All-Particles List

pc: int = 100 # Particle Count Per Particle Group

class Particle:
    def __init__(self, _c: str, rx: int, ry: int) -> None:
        self.c = _c # Assign Color to Particle
        self.x = rx # Assign Random X Pos
        self.y = ry # Assign Random Y Pos
    vx = 0
    vy = 0

# Initializing Particles
for group in particles:
    for i in range(pc):
        newp = Particle(group, random.randint(1, WIDTH-1), random.randint(1, HEIGHT-1))
        ap.append(newp)

# Rule for a Particle Group
def rule(ak, bk, g, aof=100, f=0.1):
    g = g*-0.1
    for a in ak:
        fx: float = 0
        fy: float = 0
        for b in bk:
            dx: int = a.x - b.x
            dy: int = a.y - b.y
            d: float = math.sqrt(dx*dx + dy*dy)
            if 0 < d and d < aof:
                F = g * (1/d)
                fx += (F * dx)
                fy += (F * dy)
            a.vx = (a.vx + fx) * f
            a.vy = (a.vy + fy) * f

            if a.x <= 1 or a.x >= WIDTH-1:
                a.vx *= -15
            if a.y <= 1 or a.y >= HEIGHT-1:
                a.vy *= -15
            
            a.x += a.vx
            a.y += a.vy

# Easier Referencing
for i in ap:
    particles[i.c].append(i)

r = particles["pink"]
y = particles["yellow"]
v = particles["purple"]
l = particles["lime"]
# p = particles["pink"]
# c = particles["cyan"]

# Process Loop
while run:

    screen.fill("black")

    rule(r, r, -0.1)
    rule(r, y, -0.1)
    rule(y, r, -1)
    rule(y, y, -0.4)
    rule(y, l, 0.4)
    rule(r, l, -0.9)
    rule(l, l, 1)
    rule(l, y, 0.8)
    rule(r, l, 0.3)
    rule(y, l, -0.7)
    rule(v, r, -0.7)
    rule(v, y, -0.7)
    rule(v, l, 0.1)
    rule(r, v, 1.2)
    rule(r, l, 0.8)
    rule(y, v, 0.8)
    rule(y, l, -0.8)
    rule(y,v, -0.8)
    rule(v,v, 2)
    rule(v,y, 1.2)
    rule(v,l, 0.7)
    rule(l,l, -0.1)
    rule(l,r, 0.1)
    rule(l,v, -0.1)
    rule(l,y, 2.7)

    for a in ap:
        pygame.draw.rect(screen, a.c, pygame.Rect(a.x, a.y, 1, 1))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
    
    pygame.display.update()

# Process Termination
pygame.quit()