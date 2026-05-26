import pygame, sys
from game import Game
from colors import Colors

pygame.init()

STATE_TITLE = 0
STATE_GAME = 1
MODE_SINGLE = 1
MODE_MULTI = 2

title_font = pygame.font.Font(None, 40)
big_font = pygame.font.Font(None, 60)
small_font = pygame.font.Font(None, 30)

screen = pygame.display.set_mode((500, 620))
pygame.display.set_caption("Python Tetris")

clock = pygame.time.Clock()

game_state = STATE_TITLE
game_mode = MODE_SINGLE
game1 = None
game2 = None

GAME_UPDATE = pygame.USEREVENT
pygame.time.set_timer(GAME_UPDATE, 200)

single_btn = pygame.Rect(150, 300, 200, 50)
multi_btn = pygame.Rect(150, 380, 200, 50)

def start_game(mode):
	global game_mode, game1, game2, screen
	game_mode = mode
	if mode == MODE_SINGLE:
		screen = pygame.display.set_mode((500, 620))
		game1 = Game(play_sounds=True)
		game2 = None
	else:
		screen = pygame.display.set_mode((1000, 620))
		game1 = Game(play_sounds=True)
		game2 = Game(play_sounds=False)

def return_to_title():
	global game_state, game1, game2, screen
	game_state = STATE_TITLE
	game1 = None
	game2 = None
	screen = pygame.display.set_mode((500, 620))
	pygame.mixer.music.stop()

def handle_p1_keys(key):
	if game1 and not game1.game_over:
		if key == pygame.K_a:
			game1.move_left()
		elif key == pygame.K_d:
			game1.move_right()
		elif key == pygame.K_s:
			game1.hard_drop()
		elif key == pygame.K_w:
			game1.rotate()

def handle_p1_keys_single(key):
	if game1 and not game1.game_over:
		if key == pygame.K_a:
			game1.move_left()
		elif key == pygame.K_d:
			game1.move_right()
		elif key == pygame.K_s:
			game1.hard_drop()
		elif key == pygame.K_w:
			game1.rotate()
		elif key == pygame.K_DOWN:
			game1.move_down()
			game1.update_score(0, 1)

def handle_p2_keys(key):
	if game2 and not game2.game_over:
		if key == pygame.K_LEFT:
			game2.move_left()
		elif key == pygame.K_RIGHT:
			game2.move_right()
		elif key == pygame.K_DOWN:
			game2.hard_drop()
		elif key == pygame.K_UP:
			game2.rotate()

def draw_title_screen():
	screen.fill(Colors.dark_blue)

	title_text = big_font.render("PYTHON TETRIS", True, Colors.white)
	screen.blit(title_text, title_text.get_rect(centerx=250, centery=150))

	pygame.draw.rect(screen, Colors.light_blue, single_btn, 0, 10)
	single_text = title_font.render("1 Player", True, Colors.white)
	screen.blit(single_text, single_text.get_rect(centerx=single_btn.centerx,
		centery=single_btn.centery))

	pygame.draw.rect(screen, Colors.light_blue, multi_btn, 0, 10)
	multi_text = title_font.render("2 Players", True, Colors.white)
	screen.blit(multi_text, multi_text.get_rect(centerx=multi_btn.centerx,
		centery=multi_btn.centery))

	p1_info = small_font.render("P1: A/D Move  W Rotate  S Drop", True, Colors.white)
	p2_info = small_font.render("P2: Arrows  Up Rotate  Down Drop", True, Colors.white)
	screen.blit(p1_info, p1_info.get_rect(centerx=250, centery=470))
	screen.blit(p2_info, p2_info.get_rect(centerx=250, centery=500))

	hint = small_font.render("Press 1 or 2, or click a button", True, Colors.white)
	screen.blit(hint, hint.get_rect(centerx=250, centery=560))

def draw_game():
	screen.fill(Colors.dark_blue)

	if game_mode == MODE_SINGLE:
		score_label = title_font.render("Score", True, Colors.white)
		next_label = title_font.render("Next", True, Colors.white)
		screen.blit(score_label, (365, 20))
		screen.blit(next_label, (375, 180))

		score_rect = pygame.Rect(320, 55, 170, 60)
		pygame.draw.rect(screen, Colors.light_blue, score_rect, 0, 10)
		score_value = title_font.render(str(game1.score), True, Colors.white)
		screen.blit(score_value, score_value.get_rect(centerx=score_rect.centerx,
			centery=score_rect.centery))

		next_rect = pygame.Rect(320, 215, 170, 180)
		pygame.draw.rect(screen, Colors.light_blue, next_rect, 0, 10)

		game1.draw(screen, 0, 0)

		if game1.game_over:
			go_text = big_font.render("GAME OVER", True, Colors.white)
			screen.blit(go_text, go_text.get_rect(centerx=160, centery=310))

		esc_text = small_font.render("ESC: Menu", True, Colors.white)
		screen.blit(esc_text, (10, 605))

	else:
		p1_label = title_font.render("P1", True, Colors.green)
		screen.blit(p1_label, p1_label.get_rect(centerx=160, centery=8))

		p1_score_label = title_font.render("Score", True, Colors.white)
		p1_next_label = title_font.render("Next", True, Colors.white)
		screen.blit(p1_score_label, (365, 20))
		screen.blit(p1_next_label, (375, 180))

		p1_score_rect = pygame.Rect(320, 55, 170, 60)
		pygame.draw.rect(screen, Colors.light_blue, p1_score_rect, 0, 10)
		p1_score_value = title_font.render(str(game1.score), True, Colors.white)
		screen.blit(p1_score_value, p1_score_value.get_rect(
			centerx=p1_score_rect.centerx, centery=p1_score_rect.centery))

		p1_next_rect = pygame.Rect(320, 215, 170, 180)
		pygame.draw.rect(screen, Colors.light_blue, p1_next_rect, 0, 10)

		game1.draw(screen, 0, 0)

		if game1.game_over:
			p1_go = title_font.render("GAME OVER", True, Colors.white)
			screen.blit(p1_go, p1_go.get_rect(centerx=160, centery=310))

		pygame.draw.line(screen, Colors.white, (500, 0), (500, 620), 2)

		p2_label = title_font.render("P2", True, Colors.cyan)
		screen.blit(p2_label, p2_label.get_rect(centerx=660, centery=8))

		p2_score_label = title_font.render("Score", True, Colors.white)
		p2_next_label = title_font.render("Next", True, Colors.white)
		screen.blit(p2_score_label, (865, 20))
		screen.blit(p2_next_label, (875, 180))

		p2_score_rect = pygame.Rect(820, 55, 170, 60)
		pygame.draw.rect(screen, Colors.light_blue, p2_score_rect, 0, 10)
		p2_score_value = title_font.render(str(game2.score), True, Colors.white)
		screen.blit(p2_score_value, p2_score_value.get_rect(
			centerx=p2_score_rect.centerx, centery=p2_score_rect.centery))

		p2_next_rect = pygame.Rect(820, 215, 170, 180)
		pygame.draw.rect(screen, Colors.light_blue, p2_next_rect, 0, 10)

		game2.draw(screen, 500, 0)

		if game2.game_over:
			p2_go = title_font.render("GAME OVER", True, Colors.white)
			screen.blit(p2_go, p2_go.get_rect(centerx=660, centery=310))

		if game1.game_over and game2.game_over:
			if game1.score > game2.score:
				winner = big_font.render("P1 WINS!", True, Colors.green)
			elif game2.score > game1.score:
				winner = big_font.render("P2 WINS!", True, Colors.cyan)
			else:
				winner = big_font.render("TIE!", True, Colors.yellow)
			screen.blit(winner, winner.get_rect(centerx=500, centery=310))

		esc_text = small_font.render("ESC: Menu", True, Colors.white)
		screen.blit(esc_text, (10, 605))

while True:
	for event in pygame.event.get():
		if event.type == pygame.QUIT:
			pygame.quit()
			sys.exit()

		if game_state == STATE_TITLE:
			if event.type == pygame.KEYDOWN:
				if event.key == pygame.K_1:
					game_state = STATE_GAME
					start_game(MODE_SINGLE)
				elif event.key == pygame.K_2:
					game_state = STATE_GAME
					start_game(MODE_MULTI)
			elif event.type == pygame.MOUSEBUTTONDOWN:
				if single_btn.collidepoint(event.pos):
					game_state = STATE_GAME
					start_game(MODE_SINGLE)
				elif multi_btn.collidepoint(event.pos):
					game_state = STATE_GAME
					start_game(MODE_MULTI)

		elif game_state == STATE_GAME:
			if event.type == pygame.KEYDOWN:
				if event.key == pygame.K_ESCAPE:
					return_to_title()
					continue

				if game_mode == MODE_SINGLE:
					if game1.game_over:
						game1.game_over = False
						game1.reset()
					else:
						handle_p1_keys_single(event.key)
				else:
					both_over = game1.game_over and game2.game_over
					if both_over:
						game1.game_over = False
						game1.reset()
						game2.game_over = False
						game2.reset()
					else:
						handle_p1_keys(event.key)
						handle_p2_keys(event.key)

			if event.type == GAME_UPDATE:
				if game_mode == MODE_SINGLE:
					if not game1.game_over:
						game1.move_down()
				else:
					if game1 and not game1.game_over:
						game1.move_down()
					if game2 and not game2.game_over:
						game2.move_down()

	if game_state == STATE_TITLE:
		draw_title_screen()
	elif game_state == STATE_GAME:
		draw_game()

	pygame.display.update()
	clock.tick(60)
