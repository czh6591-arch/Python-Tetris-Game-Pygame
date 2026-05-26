import pygame, sys
from game import Game
from colors import Colors

pygame.init()
pygame.mixer.init()

# Load and play background music
pygame.mixer.music.load("Sounds/music.ogg")
pygame.mixer.music.play(-1)

# Window dimensions
SINGLE_WIDTH = 500
DUAL_WIDTH = 900
HEIGHT = 620

# Fonts
title_font = pygame.font.Font(None, 40)
big_font = pygame.font.Font(None, 64)
small_font = pygame.font.Font(None, 30)

# Text surfaces
score_surface = title_font.render("Score", True, Colors.white)
next_surface = title_font.render("Next", True, Colors.white)
game_over_surface = title_font.render("GAME OVER", True, Colors.white)

# Single-player layout
score_rect_p1 = pygame.Rect(320, 55, 170, 60)
next_rect_p1 = pygame.Rect(320, 215, 170, 180)

# Two-player layout
# Board offsets: both boards start at y=10 so bottom row fits (10 + 20*30 = 610 < 620)
P1_OFFSET_X = 11
P1_OFFSET_Y = 10
P2_OFFSET_X = 469
P2_OFFSET_Y = 10
# P1 preview panel: to the right of P1 board (in the gap between boards)
P1_PREVIEW_X = 321
P1_PREVIEW_Y = 220
# P2 preview panel: to the right of P2 board
P2_PREVIEW_X = 770
P2_PREVIEW_Y = 220
# Score/next info rects for panels
dual_score_p1_rect = pygame.Rect(331, 35, 110, 55)
dual_next_p1_rect = pygame.Rect(331, 210, 110, 170)
dual_score_p2_rect = pygame.Rect(780, 35, 100, 55)
dual_next_p2_rect = pygame.Rect(780, 210, 100, 170)


def create_game():
	return Game()


def show_title_screen(screen, clock):
	selected = 0
	while True:
		for event in pygame.event.get():
			if event.type == pygame.QUIT:
				pygame.quit()
				sys.exit()
			if event.type == pygame.KEYDOWN:
				if event.key == pygame.K_UP or event.key == pygame.K_DOWN:
					selected = 1 - selected
				if event.key == pygame.K_RETURN or event.key == pygame.K_SPACE:
					return selected + 1  # 1 = single, 2 = dual

		screen.fill(Colors.dark_blue)

		# Title
		title_text = big_font.render("TETRIS", True, Colors.white)
		screen.blit(title_text, title_text.get_rect(centerx=SINGLE_WIDTH // 2, centery=160))

		# Menu options
		single_color = Colors.cyan if selected == 0 else Colors.white
		dual_color = Colors.cyan if selected == 1 else Colors.white

		single_text = title_font.render("Single Player", True, single_color)
		dual_text = title_font.render("Two Players", True, dual_color)

		single_rect = single_text.get_rect(centerx=SINGLE_WIDTH // 2, centery=300)
		dual_rect = dual_text.get_rect(centerx=SINGLE_WIDTH // 2, centery=360)

		screen.blit(single_text, single_rect)
		screen.blit(dual_text, dual_rect)

		# Selection arrow
		arrow_y = 300 if selected == 0 else 360
		arrow_text = title_font.render(">", True, Colors.cyan)
		screen.blit(arrow_text, (single_rect.left - 40, arrow_y - 20))

		# Control hints
		p1_hint = small_font.render("P1: A/D move  S drop  W rotate", True, Colors.white)
		p2_hint = small_font.render("P2: Left/Right move  Down drop  Up rotate", True, Colors.white)
		screen.blit(p1_hint, p1_hint.get_rect(centerx=SINGLE_WIDTH // 2, centery=470))
		screen.blit(p2_hint, p2_hint.get_rect(centerx=SINGLE_WIDTH // 2, centery=510))

		pygame.display.update()
		clock.tick(60)


def handle_game_event(game, event):
	if game.game_over:
		return
	if event.key == pygame.K_a:
		game.move_left()
	if event.key == pygame.K_d:
		game.move_right()
	if event.key == pygame.K_s:
		game.hard_drop()
	if event.key == pygame.K_w:
		game.rotate()


def handle_p2_event(game, event):
	if game.game_over:
		return
	if event.key == pygame.K_LEFT:
		game.move_left()
	if event.key == pygame.K_RIGHT:
		game.move_right()
	if event.key == pygame.K_DOWN:
		game.hard_drop()
	if event.key == pygame.K_UP:
		game.rotate()


def draw_single(screen, game):
	screen.fill(Colors.dark_blue)

	score_value_surface = title_font.render(str(game.score), True, Colors.white)

	screen.blit(score_surface, (365, 20, 50, 50))
	screen.blit(next_surface, (375, 180, 50, 50))

	pygame.draw.rect(screen, Colors.light_blue, score_rect_p1, 0, 10)
	screen.blit(score_value_surface, score_value_surface.get_rect(
		centerx=score_rect_p1.centerx, centery=score_rect_p1.centery))

	pygame.draw.rect(screen, Colors.light_blue, next_rect_p1, 0, 10)

	# Draw game board FIRST
	game.draw(screen, preview_x=321, preview_y=220)

	# Draw GAME OVER text ON TOP of the grid
	if game.game_over:
		screen.blit(game_over_surface, (320, 450, 50, 50))


def draw_dual(screen, game1, game2):
	screen.fill(Colors.dark_blue)

	# Player labels above each board
	p1_label = title_font.render("P1", True, Colors.cyan)
	p2_label = title_font.render("P2", True, Colors.purple)
	screen.blit(p1_label, (150, 0))
	screen.blit(p2_label, (608, 0))

	# P1 info panel labels (in gap between boards)
	screen.blit(score_surface, (351, 5))
	screen.blit(next_surface, (346, 180))

	# P2 info panel labels (to the right of P2 board)
	screen.blit(score_surface, (795, 5))
	screen.blit(next_surface, (790, 180))

	# Score values
	score1_surface = title_font.render(str(game1.score), True, Colors.white)
	score2_surface = title_font.render(str(game2.score), True, Colors.white)

	# Info panels
	pygame.draw.rect(screen, Colors.light_blue, dual_score_p1_rect, 0, 10)
	pygame.draw.rect(screen, Colors.light_blue, dual_next_p1_rect, 0, 10)
	pygame.draw.rect(screen, Colors.light_blue, dual_score_p2_rect, 0, 10)
	pygame.draw.rect(screen, Colors.light_blue, dual_next_p2_rect, 0, 10)

	screen.blit(score1_surface, score1_surface.get_rect(
		centerx=dual_score_p1_rect.centerx, centery=dual_score_p1_rect.centery))
	screen.blit(score2_surface, score2_surface.get_rect(
		centerx=dual_score_p2_rect.centerx, centery=dual_score_p2_rect.centery))

	# Draw both game boards with correct preview panel positions
	game1.draw(screen, P1_OFFSET_X, P1_OFFSET_Y, P1_PREVIEW_X, P1_PREVIEW_Y)
	game2.draw(screen, P2_OFFSET_X, P2_OFFSET_Y, P2_PREVIEW_X, P2_PREVIEW_Y)

	# Draw GAME OVER text ON TOP of each board
	if game1.game_over:
		go1 = title_font.render("GAME OVER", True, Colors.red)
		screen.blit(go1, go1.get_rect(centerx=P1_OFFSET_X + 150, centery=P1_OFFSET_Y + 300))
	if game2.game_over:
		go2 = title_font.render("GAME OVER", True, Colors.red)
		screen.blit(go2, go2.get_rect(centerx=P2_OFFSET_X + 150, centery=P2_OFFSET_Y + 300))


def main():
	screen = pygame.display.set_mode((SINGLE_WIDTH, HEIGHT))
	pygame.display.set_caption("Python Tetris")
	clock = pygame.time.Clock()

	# Show title screen and get mode
	mode = show_title_screen(screen, clock)
	is_single = (mode == 1)

	# Reinitialize display for chosen mode
	width = SINGLE_WIDTH if is_single else DUAL_WIDTH
	screen = pygame.display.set_mode((width, HEIGHT))

	game1 = create_game()
	game2 = None if is_single else create_game()

	GAME_UPDATE = pygame.USEREVENT
	pygame.time.set_timer(GAME_UPDATE, 200)

	while True:
		for event in pygame.event.get():
			if event.type == pygame.QUIT:
				pygame.quit()
				sys.exit()

			if event.type == pygame.KEYDOWN:
				# Per-player game-over / restart handling
				# can_restart ensures the same keypress that caused the loss
				# cannot immediately restart (must wait one keypress).
				# In dual mode, only restart when BOTH players are game over.
				both_over = is_single or (game2 and game2.game_over)

				# Mark can_restart=True on the keypress after game over
				if game1.game_over and not game1.can_restart:
					game1.can_restart = True
				elif game1.can_restart and both_over:
					game1.reset()

				if not is_single and game2:
					both_over_p2 = game1.game_over
					if game2.game_over and not game2.can_restart:
						game2.can_restart = True
					elif game2.can_restart and both_over_p2:
						game2.reset()

				# P1 controls: A/D/S/W
				handle_game_event(game1, event)

				# P2 controls: arrow keys
				if not is_single and game2:
					handle_p2_event(game2, event)

			# Auto move down for both players
			if event.type == GAME_UPDATE:
				if not game1.game_over:
					game1.move_down()
				if not is_single and game2 and not game2.game_over:
					game2.move_down()

		# Draw
		if is_single:
			draw_single(screen, game1)
		else:
			draw_dual(screen, game1, game2)

		pygame.display.update()
		clock.tick(60)


if __name__ == "__main__":
	main()
