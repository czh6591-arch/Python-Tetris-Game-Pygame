import pygame, sys
from game import Game
from colors import Colors

pygame.init()

title_font = pygame.font.Font(None, 40)
menu_font = pygame.font.Font(None, 50)
big_font = pygame.font.Font(None, 70)

clock = pygame.time.Clock()

STATE_TITLE = 0
STATE_PLAYING = 1

state = STATE_TITLE
num_players = 1

screen = pygame.display.set_mode((500, 620))
pygame.display.set_caption("Python Tetris")

GAME_UPDATE_P1 = pygame.USEREVENT
GAME_UPDATE_P2 = pygame.USEREVENT + 1

def draw_title_screen():
	screen.fill(Colors.dark_blue)
	title_surface = big_font.render("TETRIS", True, Colors.white)
	title_rect = title_surface.get_rect(centerx=screen.get_width()//2, centery=150)
	screen.blit(title_surface, title_rect)

	option1_surface = menu_font.render("1 - Single Player", True, Colors.white)
	option1_rect = option1_surface.get_rect(centerx=screen.get_width()//2, centery=320)
	screen.blit(option1_surface, option1_rect)

	option2_surface = menu_font.render("2 - Two Players", True, Colors.white)
	option2_rect = option2_surface.get_rect(centerx=screen.get_width()//2, centery=400)
	screen.blit(option2_surface, option2_rect)

	hint_surface = title_font.render("Press 1 or 2 to start", True, Colors.light_blue)
	hint_rect = hint_surface.get_rect(centerx=screen.get_width()//2, centery=500)
	screen.blit(hint_surface, hint_rect)

def draw_single_player(game1):
	score_surface = title_font.render("Score", True, Colors.white)
	next_surface = title_font.render("Next", True, Colors.white)
	game_over_surface = title_font.render("GAME OVER", True, Colors.white)
	score_rect = pygame.Rect(320, 55, 170, 60)
	next_rect = pygame.Rect(320, 215, 170, 180)

	score_value_surface = title_font.render(str(game1.score), True, Colors.white)

	screen.fill(Colors.dark_blue)
	screen.blit(score_surface, (365, 20, 50, 50))
	screen.blit(next_surface, (375, 180, 50, 50))

	if game1.game_over:
		screen.blit(game_over_surface, (320, 450, 50, 50))

	pygame.draw.rect(screen, Colors.light_blue, score_rect, 0, 10)
	screen.blit(score_value_surface, score_value_surface.get_rect(centerx=score_rect.centerx,
		centery=score_rect.centery))
	pygame.draw.rect(screen, Colors.light_blue, next_rect, 0, 10)
	game1.draw(screen)
	game1.draw_next(screen, 270, 270)

def draw_two_player(game1, game2):
	screen.fill(Colors.dark_blue)

	# P1 label
	p1_label = title_font.render("Player 1 [A/D/W/S]", True, Colors.white)
	screen.blit(p1_label, (60, 5))

	# P1 score
	p1_score_rect = pygame.Rect(320, 55, 150, 50)
	pygame.draw.rect(screen, Colors.light_blue, p1_score_rect, 0, 10)
	p1_score_val = title_font.render(str(game1.score), True, Colors.white)
	screen.blit(p1_score_val, p1_score_val.get_rect(centerx=p1_score_rect.centerx, centery=p1_score_rect.centery))
	p1_score_label = title_font.render("Score", True, Colors.white)
	screen.blit(p1_score_label, (350, 25))

	# P1 next
	p1_next_rect = pygame.Rect(320, 160, 150, 150)
	pygame.draw.rect(screen, Colors.light_blue, p1_next_rect, 0, 10)
	p1_next_label = title_font.render("Next", True, Colors.white)
	screen.blit(p1_next_label, (360, 130))

	# P1 game board
	game1.draw(screen, 11, 30)
	game1.draw_next(screen, 270, 215)

	if game1.game_over:
		go_surface = title_font.render("GAME OVER", True, Colors.red)
		screen.blit(go_surface, (80, 600))

	# P2 area offset
	p2_x_offset = 500

	# P2 label
	p2_label = title_font.render("Player 2 [Arrows]", True, Colors.white)
	screen.blit(p2_label, (p2_x_offset + 60, 5))

	# P2 score
	p2_score_rect = pygame.Rect(p2_x_offset + 320, 55, 150, 50)
	pygame.draw.rect(screen, Colors.light_blue, p2_score_rect, 0, 10)
	p2_score_val = title_font.render(str(game2.score), True, Colors.white)
	screen.blit(p2_score_val, p2_score_val.get_rect(centerx=p2_score_rect.centerx, centery=p2_score_rect.centery))
	p2_score_label = title_font.render("Score", True, Colors.white)
	screen.blit(p2_score_label, (p2_x_offset + 350, 25))

	# P2 next
	p2_next_rect = pygame.Rect(p2_x_offset + 320, 160, 150, 150)
	pygame.draw.rect(screen, Colors.light_blue, p2_next_rect, 0, 10)
	p2_next_label = title_font.render("Next", True, Colors.white)
	screen.blit(p2_next_label, (p2_x_offset + 360, 130))

	# P2 game board
	game2.draw(screen, p2_x_offset + 11, 30)
	game2.draw_next(screen, p2_x_offset + 270, 215)

	if game2.game_over:
		go_surface = title_font.render("GAME OVER", True, Colors.red)
		screen.blit(go_surface, (p2_x_offset + 80, 600))

game1 = None
game2 = None

while True:
	for event in pygame.event.get():
		if event.type == pygame.QUIT:
			pygame.quit()
			sys.exit()

		if state == STATE_TITLE:
			if event.type == pygame.KEYDOWN:
				if event.key == pygame.K_1:
					num_players = 1
					screen = pygame.display.set_mode((500, 620))
					game1 = Game()
					pygame.time.set_timer(GAME_UPDATE_P1, 200)
					state = STATE_PLAYING
				elif event.key == pygame.K_2:
					num_players = 2
					screen = pygame.display.set_mode((1000, 640))
					game1 = Game()
					game2 = Game()
					pygame.time.set_timer(GAME_UPDATE_P1, 200)
					pygame.time.set_timer(GAME_UPDATE_P2, 200)
					state = STATE_PLAYING

		elif state == STATE_PLAYING:
			if event.type == pygame.KEYDOWN:
				# P1 controls: A/D/W/S
				if game1 and not game1.game_over:
					if event.key == pygame.K_a:
						game1.move_left()
					elif event.key == pygame.K_d:
						game1.move_right()
					elif event.key == pygame.K_w:
						game1.rotate()
					elif event.key == pygame.K_s:
						game1.hard_drop()

				# P2 controls: arrows (only in 2-player mode)
				if num_players == 2 and game2 and not game2.game_over:
					if event.key == pygame.K_LEFT:
						game2.move_left()
					elif event.key == pygame.K_RIGHT:
						game2.move_right()
					elif event.key == pygame.K_UP:
						game2.rotate()
					elif event.key == pygame.K_DOWN:
						game2.hard_drop()

				# Reset on any key if all games are over
				if num_players == 1 and game1 and game1.game_over:
					if event.key not in (pygame.K_a, pygame.K_d, pygame.K_w, pygame.K_s):
						game1.game_over = False
						game1.reset()
				elif num_players == 2 and game1 and game2 and game1.game_over and game2.game_over:
					game1.game_over = False
					game1.reset()
					game2.game_over = False
					game2.reset()

			if event.type == GAME_UPDATE_P1 and game1 and not game1.game_over:
				game1.move_down()
			if event.type == GAME_UPDATE_P2 and num_players == 2 and game2 and not game2.game_over:
				game2.move_down()

	# Drawing
	if state == STATE_TITLE:
		draw_title_screen()
	elif state == STATE_PLAYING:
		if num_players == 1:
			draw_single_player(game1)
		else:
			draw_two_player(game1, game2)

	pygame.display.update()
	clock.tick(60)
