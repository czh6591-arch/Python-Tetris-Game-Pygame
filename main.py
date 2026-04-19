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

screen = pygame.display.set_mode((SCREEN_WIDTH_SINGLE, SCREEN_HEIGHT))
pygame.display.set_caption("Python Tetris")

clock = pygame.time.Clock()

game_state = MENU

GAME_UPDATE_P1 = pygame.USEREVENT + 1
GAME_UPDATE_P2 = pygame.USEREVENT + 2

def draw_menu(screen):
	screen.fill(Colors.dark_blue)
	
	title_surface = large_font.render("TETRIS", True, Colors.cyan)
	title_rect = title_surface.get_rect(centerx = SCREEN_WIDTH_SINGLE // 2, centery = 150)
	screen.blit(title_surface, title_rect)
	
	menu_title = title_font.render("Select Game Mode", True, Colors.white)
	menu_title_rect = menu_title.get_rect(centerx = SCREEN_WIDTH_SINGLE // 2, centery = 250)
	screen.blit(menu_title, menu_title_rect)
	
	option1 = menu_font.render("1 - Single Player", True, Colors.green)
	option1_rect = option1.get_rect(centerx = SCREEN_WIDTH_SINGLE // 2, centery = 330)
	screen.blit(option1, option1_rect)
	
	option2 = menu_font.render("2 - Two Players", True, Colors.orange)
	option2_rect = option2.get_rect(centerx = SCREEN_WIDTH_SINGLE // 2, centery = 400)
	screen.blit(option2, option2_rect)
	
	instruction1 = title_font.render("P1: A=Left, D=Right, W=Rotate, S=Hard Drop", True, Colors.white)
	instruction1_rect = instruction1.get_rect(centerx = SCREEN_WIDTH_SINGLE // 2, centery = 480)
	screen.blit(instruction1, instruction1_rect)
	
	instruction2 = title_font.render("P2: Left=Left, Right=Right, Up=Rotate, Down=Hard Drop", True, Colors.white)
	instruction2_rect = instruction2.get_rect(centerx = SCREEN_WIDTH_SINGLE // 2, centery = 520)
	screen.blit(instruction2, instruction2_rect)
	
	pygame.display.update()

def draw_single_game(screen, game):
	score_surface = title_font.render("Score", True, Colors.white)
	next_surface = title_font.render("Next", True, Colors.white)
	game_over_surface = title_font.render("GAME OVER", True, Colors.white)
	controls_surface = title_font.render("A=Left D=Right W/Up=Rotate S=Hard Drop", True, Colors.light_blue)

	score_rect = pygame.Rect(320, 55, 170, 60)
	next_rect = pygame.Rect(320, 215, 170, 180)

	score_value_surface = title_font.render(str(game.score), True, Colors.white)

	screen.fill(Colors.dark_blue)
	screen.blit(score_surface, (365, 20, 50, 50))
	screen.blit(next_surface, (375, 180, 50, 50))
	screen.blit(controls_surface, (10, 585, 50, 50))

	if game.game_over == True:
		screen.blit(game_over_surface, (320, 450, 50, 50))

	pygame.draw.rect(screen, Colors.light_blue, score_rect, 0, 10)
	screen.blit(score_value_surface, score_value_surface.get_rect(centerx = score_rect.centerx, 
		centery = score_rect.centery))
	pygame.draw.rect(screen, Colors.light_blue, next_rect, 0, 10)
	game.draw(screen, 270, 270, 255, 255)

	pygame.display.update()

def draw_two_player_game(screen, game1, game2):
	screen.fill(Colors.dark_blue)
	
	p1_label = title_font.render("P1", True, Colors.green)
	screen.blit(p1_label, (120, 5, 50, 50))
	
	p1_score_label = title_font.render("Score", True, Colors.white)
	screen.blit(p1_score_label, (300, 20, 50, 50))
	p1_score_rect = pygame.Rect(290, 55, 100, 60)
	pygame.draw.rect(screen, Colors.light_blue, p1_score_rect, 0, 10)
	p1_score_value = title_font.render(str(game1.score), True, Colors.white)
	screen.blit(p1_score_value, p1_score_value.get_rect(centerx = p1_score_rect.centerx, centery = p1_score_rect.centery))
	
	p1_next_label = title_font.render("Next", True, Colors.white)
	screen.blit(p1_next_label, (305, 140, 50, 50))
	p1_next_rect = pygame.Rect(290, 170, 100, 100)
	pygame.draw.rect(screen, Colors.light_blue, p1_next_rect, 0, 10)
	
	p2_label = title_font.render("P2", True, Colors.orange)
	screen.blit(p2_label, (550, 5, 50, 50))
	
	p2_score_label = title_font.render("Score", True, Colors.white)
	screen.blit(p2_score_label, (730, 20, 50, 50))
	p2_score_rect = pygame.Rect(720, 55, 100, 60)
	pygame.draw.rect(screen, Colors.light_blue, p2_score_rect, 0, 10)
	p2_score_value = title_font.render(str(game2.score), True, Colors.white)
	screen.blit(p2_score_value, p2_score_value.get_rect(centerx = p2_score_rect.centerx, centery = p2_score_rect.centery))
	
	p2_next_label = title_font.render("Next", True, Colors.white)
	screen.blit(p2_next_label, (735, 140, 50, 50))
	p2_next_rect = pygame.Rect(720, 170, 100, 100)
	pygame.draw.rect(screen, Colors.light_blue, p2_next_rect, 0, 10)
	
	game1.grid.draw(screen)
	ghost_offset1 = game1.get_ghost_offset()
	game1.current_block.draw_ghost(screen, game1.grid_offset_x, game1.grid_offset_y, ghost_offset1)
	game1.current_block.draw(screen, game1.grid_offset_x, game1.grid_offset_y)
	
	if game1.next_block.id == 3:
		game1.next_block.draw(screen, 300, 210)
	elif game1.next_block.id == 4:
		game1.next_block.draw(screen, 300, 200)
	else:
		game1.next_block.draw(screen, 305, 195)
	
	game2.grid.draw(screen)
	ghost_offset2 = game2.get_ghost_offset()
	game2.current_block.draw_ghost(screen, game2.grid_offset_x, game2.grid_offset_y, ghost_offset2)
	game2.current_block.draw(screen, game2.grid_offset_x, game2.grid_offset_y)
	
	if game2.next_block.id == 3:
		game2.next_block.draw(screen, 730, 210)
	elif game2.next_block.id == 4:
		game2.next_block.draw(screen, 730, 200)
	else:
		game2.next_block.draw(screen, 735, 195)
	
	if game1.game_over:
		game_over_p1 = title_font.render("GAME OVER P1", True, Colors.red)
		screen.blit(game_over_p1, (50, 300, 50, 50))
	if game2.game_over:
		game_over_p2 = title_font.render("GAME OVER P2", True, Colors.red)
		screen.blit(game_over_p2, (480, 300, 50, 50))
	
	controls1 = title_font.render("P1: A/D=Move W=Rotate S=Drop", True, Colors.green)
	screen.blit(controls1, (10, 585, 50, 50))
	controls2 = title_font.render("P2: Arrows=Move Up=Rotate Down=Drop", True, Colors.orange)
	screen.blit(controls2, (430, 585, 50, 50))
	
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
					game_p1 = Game(grid_offset_x=11, grid_offset_y=11, play_music=True)
					game_p2 = Game(grid_offset_x=441, grid_offset_y=11, play_music=False)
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
