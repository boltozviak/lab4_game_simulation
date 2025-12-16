import pygame
import os
from math import floor
# from pygamevideo import Video


pygame.init()

width = 320
height = 256

screen = pygame.display.set_mode((width, height), pygame.SCALED)
running = True

# --TEXT ENGINE--

#порядок символов в png шрифта - используется second_font.png
order = ["`", "1", "2", "3", "4", "5", "6", "7", "8", "9", "0", "-", "+", "!", "@", "#", "$", "%", "^", "&", "*", "(", ")", "_", "=", "{", "}", "[", "]", "|", "/", ":", ";", '"', "'", "<", ",", ">", ".", "?", "/", "A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z", "a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"]

spacing = 6 # расстояние между буквами
charsize = 8 # не менять
widthlmt = 50 # кол-во символов в строке
index = 0 # хз
running = True

font = pygame.image.load("data/fonts/second_font.png").convert()
font.set_colorkey((0, 0, 0))

def load_spritesheet(image, crop):
	new_image = image.subsurface(crop[0] * crop[2], crop[1] * crop[3], crop[2], crop[3])

	return new_image

def rendertext(text, pos):
	# char start posistion [0, 0]
	charpos = [0, 0]

	# Gets the width of the amount of character
	sheetwidth = (font.get_width() / charsize)
		
	# Rendering
	for char in text:
		# Checks if the character is in the order
		if char in order:
			# Gets the letter from the character
			surf = load_spritesheet(font, (order.index(char) % sheetwidth, floor(order.index(char) / sheetwidth), charsize, charsize))
			# Renders and Moves the character position 
			
			
			screen.blit(surf, (charpos[0] + pos[0], charpos[1] + pos[1]))
			charpos[0] += spacing

		# Move when char is space
		if char == " ":
			charpos[0] += spacing

		# Finishes when text is rendered
		if charpos[0] / spacing > widthlmt and char == " ":
			charpos[0] = 0
			charpos[1] += charsize + 2
               
delaytimer = 0
delayedtext = ""
done = False
index = 0

def rendertexttype(text, pos, delay):
	# gets the vars
	global delaytimer, delayedtext, done, index
	# func
	delaytimer += 1
	if not done:
		if delay < delaytimer:
			if index < len(text):
				# Adds a character from the text every time the delay time is greater than the delay
				delaytimer = 0
				delayedtext = delayedtext + text[index]
				index += 1
			else:
				done = True

	# Renders the text
	rendertext(delayedtext, pos)

#####################


goose_img = pygame.image.load("data/images/disering_goose.jpg").convert()
goose_img = pygame.transform.scale(goose_img, (goose_img.get_width() * 0.5 , goose_img.get_height() * 0.5))
x = 0
y = 30
z = 0
clock = pygame.time.Clock()

delta_time = 0.1

moving_up, moving_down, moving_left, moving_right = False, False, False, False

while running:
    screen.fill((0, 0, 0))

    rendertexttype('"The quick, brown fox jumped over the lazy dog + very very very very"', [0, 0], 1)

    # screen.blit(goose_img, (x, y))
    hitbox = pygame.Rect(x, y, goose_img.get_width(), goose_img.get_height())


    mpos = pygame.mouse.get_pos()


    target = pygame.Rect(300, 0, 160, 280)
    collision = hitbox.colliderect(target)
    m_collision = target.collidepoint(mpos)
    pygame.draw.rect(screen, (255 * collision, 255 * m_collision, 0), target)

    if moving_up:
        y -= 200 * delta_time
    elif moving_down:
        y += 200 * delta_time
    elif moving_right:
        x += 200 * delta_time
    elif moving_left:
        x -= 200 * delta_time

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_d:
                moving_right = True
            if event.key == pygame.K_a:
                moving_left = True
            if event.key == pygame.K_w:
                moving_up = True
            if event.key == pygame.K_s:
                moving_down = True
        if event.type == pygame.KEYUP:
            if event.key == pygame.K_d:
                moving_right = False
            if event.key == pygame.K_a:
                moving_left = False
            if event.key == pygame.K_w:
                moving_up = False
            if event.key == pygame.K_s:
                moving_down = False

    pygame.display.flip()

    delta_time = clock.tick(60) / 1000
    delta_time = max(0.001, min(0.1, delta_time))

pygame.quit()

#//////////////////////////////////////////////////#    

# pygame.init()
# screen = pygame.display.set_mode((1600, 1400))
# done = False
# clock = pygame.time.Clock()

# video = Video("goose_dance.mp4")
# video.play()

# while not done:
#     for event in pygame.event.get():
#         if event.type == pygame.QUIT:
#             done = True
    
    
#     video.draw_to(screen, (0, 0))
#     screen.fill((0, 0, 0))
#     # screen.blit(get_image("images/гусь1.jpeg"), (20, 20))
#     # screen.blit(get_image("images/begin.png"), (100, 100))
#     # screen.blit(get_image("images/settings.png"), (300, 300))
#     # screen.blit(get_image("images/left.png"), (500, 500))

#     pygame.display.flip()
#     clock.tick(60)

# class SceneBase:
#     def __init__(self):
#         self.next = self

#     def process_input(self, events):
#         print("input")

#     def update(self):
#         print("update")

#     def render(self, screen):
#         print("render")

#     def switch_to_scene(self, next_scene):
#         self.next = next_scene

# main()