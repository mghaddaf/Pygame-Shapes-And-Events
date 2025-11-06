import pygame
WIDTH = 1000
HEIGHT = 600
TITLE = "pygame shapes and events"
message = ""
screen = pygame.display.set_mode((1000, 600))
pygame.display.set_caption("pygame shapes and events")
run = True
class Circle():
    def __init__(self, radius, x, y, color):
        self.radius = radius
        self.x = x
        self.y = y
        self.color = color
    def draw(self):
        pygame.draw.circle(screen,self.color, (self.x, self.y), self.radius, 0)
sphere = Circle(50, 70, 70, "red")

while run:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            sphere.radius = sphere.radius + 10
            sphere.draw()
        # if event.type == pygame.MOUSEBUTTONUP:
        #     sphere.radius = sphere.radius - 10
            # sphere.draw()
        if event.type == pygame.MOUSEMOTION:
            sphere2pos = pygame.mouse.get_pos()
            sphere2 = Circle(1, sphere2pos[0], sphere2pos[1], "blue")
            sphere2.draw()
    pygame.display.update()
