import pygame, sys
from game import Game
from colors import Colors

pygame.init()

MENU = 0
PLAYING_SINGLE = 1
PLAYING_TWO = 2

SCREEN_WIDTH_SINGLE = 500
SCREEN_WIDTH_TWO = 850
SCREEN_HEIGHT = 620

title_font = pygame.font.Font(None, 40)
large_font = pygame.font.Font(None, 80)
menu_font = pygame.font.Font(None, 50)
small_font = pygame.font.Font(None, 30)
tiny_font = pygame.font.Font(None, 24)

screen = pygame.display.set_mode((SCREEN_WIDTH_SINGLE, SCREEN_HEIGHT))
pygame.display.set_caption("Python Tetris")

clock = pygame.time.Clock()

game_state = MENU

GAME_UPDATE_P1 = pygame.USEREVENT + 1
GAME_UPDATE_P2 = pygame.USEREVENT + 2

def draw_text_wrapped(screen, text, font, color, center_x, start_y, line_spacing=35):
	lines = text.split('\n')
	for i, line in enumerate(lines):
		surface = font.render(line, True, color)
		rect = surface.get_rect(centerx=center_x, centery=start_y + i * line_spacing)
		screen.blit(surface, rect)

def draw_menu(screen):
	screen.fill(Colors.dark_blue)
	
	title_surface = large_font.render("TETRIS", True, Colors.cyan)
	title_rect = title_surface.get_rect(centerx = SCREEN_WIDTH_SINGLE // 2, centery = 120)
	screen.blit(title_surface, title_rect)
	
	menu_title = title_font.render("Select Game Mode", True, Colors.white)
	menu_title_rect = menu_title.get_rect(centerx = SCREEN_WIDTH_SINGLE // 2, centery = 200)
	screen.blit(menu_title, menu_title_rect)
	
	option1 = menu_font.render("1 - Single Player", True, Colors.green)
	option1_rect = option1.get_rect(centerx = SCREEN_WIDTH_SINGLE // 2, centery = 280)
	screen.blit(option1, option1_rect)
	
	option2 = menu_font.render("2 - Two Players", True, Colors.orange)
	option2_rect = option2.get_rect(centerx = SCREEN_WIDTH_SINGLE // 2, centery = 340)
	screen.blit(option2, option2_rect)
	
	p1_instructions = "Player 1 (Green):\nA = Left  |  D = Right  |  W = Rotate  |  S = Hard Drop"
	draw_text_wrapped(screen, p1_instructions, small_font, Colors.green, SCREEN_WIDTH_SINGLE // 2, 420)
	
	p2_instructions = "Player 2 (Orange):\n<- = Left  |  -> = Right  |  ^ = Rotate  |  v = Hard Drop"
	draw_text_wrapped(screen, p2_instructions, small_font, Colors.orange, SCREEN_WIDTH_SINGLE // 2, 480)
	
	esc_instructions = "Press ESC to return to menu"
	esc_surface = small_font.render(esc_instructions, True, Colors.white)
	esc_rect = esc_surface.get_rect(centerx = SCREEN_WIDTH_SINGLE // 2, centery = 560)
	screen.blit(esc_surface, esc_rect)
	
	pygame.display.update()

def draw_single_game(screen, game):
	score_surface = title_font.render("Score", True, Colors.white)
	next_surface = title_font.render("Next", True, Colors.white)
	game_over_surface = title_font.render("GAME OVER", True, Colors.white)
	restart_surface = small_font.render("Press SPACE to restart, ESC for menu", True, Colors.white)
	controls_surface = tiny_font.render("A=Left | D=Right | W/Up=Rotate | S=Hard Drop | Down=Move", True, Colors.white)

	score_rect = pygame.Rect(320, 55, 170, 60)
	next_rect = pygame.Rect(320, 215, 170, 180)
	info_bg_rect = pygame.Rect(5, 580, 490, 35)

	score_value_surface = title_font.render(str(game.score), True, Colors.white)

	screen.fill(Colors.dark_blue)
	
	game.grid.draw(screen)
	ghost_offset = game.get_ghost_offset()
	game.current_block.draw_ghost(screen, game.grid_offset_x, game.grid_offset_y, ghost_offset)
	game.current_block.draw(screen, game.grid_offset_x, game.grid_offset_y)
	
	screen.blit(score_surface, (365, 20, 50, 50))
	screen.blit(next_surface, (375, 180, 50, 50))

	pygame.draw.rect(screen, Colors.light_blue, score_rect, 0, 10)
	screen.blit(score_value_surface, score_value_surface.get_rect(centerx = score_rect.centerx, 
		centery = score_rect.centery))
	pygame.draw.rect(screen, Colors.light_blue, next_rect, 0, 10)
	
	game.next_block.draw_preview(screen, 405, 305, 25)

	if game.game_over == True:
		screen.blit(game_over_surface, (320, 450, 50, 50))
		screen.blit(restart_surface, restart_surface.get_rect(centerx = SCREEN_WIDTH_SINGLE // 2, centery = 500))

	pygame.draw.rect(screen, Colors.dark_grey, info_bg_rect, 0, 5)
	screen.blit(controls_surface, controls_surface.get_rect(centerx = SCREEN_WIDTH_SINGLE // 2, centery = 597))

	pygame.display.update()

def draw_two_player_game(screen, game1, game2):
	screen.fill(Colors.dark_blue)
	
	p1_bg = pygame.Rect(10, 10, 405, 555)
	p2_bg = pygame.Rect(435, 10, 405, 555)
	pygame.draw.rect(screen, (50, 50, 80), p1_bg, 0, 10)
	pygame.draw.rect(screen, (50, 50, 80), p2_bg, 0, 10)
	
	p1_label_bg = pygame.Rect(10, 10, 405, 35)
	p2_label_bg = pygame.Rect(435, 10, 405, 35)
	pygame.draw.rect(screen, Colors.green, p1_label_bg, 0, 10)
	pygame.draw.rect(screen, Colors.orange, p2_label_bg, 0, 10)
	
	p1_label = title_font.render("PLAYER 1", True, Colors.white)
	p1_label_rect = p1_label.get_rect(centerx = 212, centery = 27)
	screen.blit(p1_label, p1_label_rect)
	
	p2_label = title_font.render("PLAYER 2", True, Colors.white)
	p2_label_rect = p2_label.get_rect(centerx = 637, centery = 27)
	screen.blit(p2_label, p2_label_rect)
	
	game1.grid.draw(screen)
	ghost_offset1 = game1.get_ghost_offset()
	game1.current_block.draw_ghost(screen, game1.grid_offset_x, game1.grid_offset_y, ghost_offset1)
	game1.current_block.draw(screen, game1.grid_offset_x, game1.grid_offset_y)
	
	game2.grid.draw(screen)
	ghost_offset2 = game2.get_ghost_offset()
	game2.current_block.draw_ghost(screen, game2.grid_offset_x, game2.grid_offset_y, ghost_offset2)
	game2.current_block.draw(screen, game2.grid_offset_x, game2.grid_offset_y)
	
	p1_score_label = small_font.render("SCORE", True, Colors.white)
	screen.blit(p1_score_label, (335, 55, 50, 50))
	p1_score_rect = pygame.Rect(330, 80, 75, 45)
	pygame.draw.rect(screen, Colors.light_blue, p1_score_rect, 0, 8)
	p1_score_value = title_font.render(str(game1.score), True, Colors.white)
	screen.blit(p1_score_value, p1_score_value.get_rect(centerx = p1_score_rect.centerx, centery = p1_score_rect.centery))
	
	p1_next_label = small_font.render("NEXT", True, Colors.white)
	screen.blit(p1_next_label, (340, 145, 50, 50))
	p1_next_rect = pygame.Rect(330, 175, 75, 80)
	pygame.draw.rect(screen, Colors.light_blue, p1_next_rect, 0, 8)
	game1.next_block.draw_preview(screen, 367, 215, 18)
	
	p2_score_label = small_font.render("SCORE", True, Colors.white)
	screen.blit(p2_score_label, (760, 55, 50, 50))
	p2_score_rect = pygame.Rect(755, 80, 75, 45)
	pygame.draw.rect(screen, Colors.light_blue, p2_score_rect, 0, 8)
	p2_score_value = title_font.render(str(game2.score), True, Colors.white)
	screen.blit(p2_score_value, p2_score_value.get_rect(centerx = p2_score_rect.centerx, centery = p2_score_rect.centery))
	
	p2_next_label = small_font.render("NEXT", True, Colors.white)
	screen.blit(p2_next_label, (765, 145, 50, 50))
	p2_next_rect = pygame.Rect(755, 175, 75, 80)
	pygame.draw.rect(screen, Colors.light_blue, p2_next_rect, 0, 8)
	game2.next_block.draw_preview(screen, 792, 215, 18)
	
	if game1.game_over:
		game_over_p1 = title_font.render("GAME OVER", True, Colors.red)
		screen.blit(game_over_p1, game_over_p1.get_rect(centerx = 165, centery = 320))
	if game2.game_over:
		game_over_p2 = title_font.render("GAME OVER", True, Colors.red)
		screen.blit(game_over_p2, game_over_p2.get_rect(centerx = 590, centery = 320))
	
	if game1.game_over and game2.game_over:
		both_over = small_font.render("Press SPACE to restart, ESC for menu", True, Colors.white)
		screen.blit(both_over, both_over.get_rect(centerx = SCREEN_WIDTH_TWO // 2, centery = 400))
	
	info_bg_rect1 = pygame.Rect(10, 575, 405, 35)
	info_bg_rect2 = pygame.Rect(435, 575, 405, 35)
	pygame.draw.rect(screen, Colors.dark_grey, info_bg_rect1, 0, 5)
	pygame.draw.rect(screen, Colors.dark_grey, info_bg_rect2, 0, 5)
	
	controls1 = tiny_font.render("A=Left | D=Right | W=Rotate | S=Drop", True, Colors.green)
	controls1_rect = controls1.get_rect(centerx = 212, centery = 592)
	screen.blit(controls1, controls1_rect)
	
	controls2 = tiny_font.render("<-=Left | ->=Right | ^=Rotate | v=Drop", True, Colors.orange)
	controls2_rect = controls2.get_rect(centerx = 637, centery = 592)
	screen.blit(controls2, controls2_rect)
	
	pygame.display.update()

game = None
game_p1 = None
game_p2 = None

pygame.time.set_timer(GAME_UPDATE_P1, 200)

while True:
	for event in pygame.event.get():
		if event.type == pygame.QUIT:
			pygame.quit()
			sys.exit()
		
		if game_state == MENU:
			if event.type == pygame.KEYDOWN:
				if event.key == pygame.K_1:
					game_state = PLAYING_SINGLE
					screen = pygame.display.set_mode((SCREEN_WIDTH_SINGLE, SCREEN_HEIGHT))
					game = Game()
				elif event.key == pygame.K_2:
					game_state = PLAYING_TWO
					screen = pygame.display.set_mode((SCREEN_WIDTH_TWO, SCREEN_HEIGHT))
					game_p1 = Game(grid_offset_x=20, grid_offset_y=55, play_music=True)
					game_p2 = Game(grid_offset_x=445, grid_offset_y=55, play_music=False)
					pygame.time.set_timer(GAME_UPDATE_P1, 200)
					pygame.time.set_timer(GAME_UPDATE_P2, 200)
		
		elif game_state == PLAYING_SINGLE:
			if event.type == pygame.KEYDOWN:
				if game.game_over == True:
					if event.key == pygame.K_SPACE:
						game.game_over = False
						game.reset()
					elif event.key == pygame.K_ESCAPE:
						game_state = MENU
						screen = pygame.display.set_mode((SCREEN_WIDTH_SINGLE, SCREEN_HEIGHT))
				else:
					if event.key == pygame.K_a:
						game.move_left()
					if event.key == pygame.K_d:
						game.move_right()
					if event.key == pygame.K_DOWN:
						game.move_down()
						game.update_score(0, 1)
					if event.key == pygame.K_s:
						game.hard_drop()
					if event.key == pygame.K_w or event.key == pygame.K_UP:
						game.rotate()
					if event.key == pygame.K_ESCAPE:
						game_state = MENU
						screen = pygame.display.set_mode((SCREEN_WIDTH_SINGLE, SCREEN_HEIGHT))
			
			if event.type == GAME_UPDATE_P1 and game.game_over == False:
				game.move_down()
		
		elif game_state == PLAYING_TWO:
			if event.type == pygame.KEYDOWN:
				if game_p1.game_over and game_p2.game_over:
					if event.key == pygame.K_SPACE:
						game_p1.reset()
						game_p2.reset()
					elif event.key == pygame.K_ESCAPE:
						game_state = MENU
						screen = pygame.display.set_mode((SCREEN_WIDTH_SINGLE, SCREEN_HEIGHT))
				else:
					if game_p1.game_over == False:
						if event.key == pygame.K_a:
							game_p1.move_left()
						if event.key == pygame.K_d:
							game_p1.move_right()
						if event.key == pygame.K_w:
							game_p1.rotate()
						if event.key == pygame.K_s:
							game_p1.hard_drop()
					
					if game_p2.game_over == False:
						if event.key == pygame.K_LEFT:
							game_p2.move_left()
						if event.key == pygame.K_RIGHT:
							game_p2.move_right()
						if event.key == pygame.K_UP:
							game_p2.rotate()
						if event.key == pygame.K_DOWN:
							game_p2.hard_drop()
					
					if event.key == pygame.K_ESCAPE:
						game_state = MENU
						screen = pygame.display.set_mode((SCREEN_WIDTH_SINGLE, SCREEN_HEIGHT))
			
			if event.type == GAME_UPDATE_P1 and game_p1.game_over == False:
				game_p1.move_down()
			if event.type == GAME_UPDATE_P2 and game_p2.game_over == False:
				game_p2.move_down()
	
	if game_state == MENU:
		draw_menu(screen)
	elif game_state == PLAYING_SINGLE:
		draw_single_game(screen, game)
	elif game_state == PLAYING_TWO:
		draw_two_player_game(screen, game_p1, game_p2)
	
	clock.tick(60)
