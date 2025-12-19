import pygame,sys
from game import Game
from colors import Colors

pygame.init()

title_font = pygame.font.Font(None, 40)
score_surface = title_font.render("Score", True, Colors.white)
next_surface = title_font.render("Next", True, Colors.white)
game_over_surface = title_font.render("GAME OVER", True, Colors.white)
menu_title = title_font.render("TETRIS", True, Colors.white)
normal_mode_text = title_font.render("Normal Mode", True, Colors.white)
hard_mode_text = title_font.render("Hard Mode", True, Colors.white)

score_rect = pygame.Rect(320, 55, 170, 60)
next_rect = pygame.Rect(320, 215, 170, 180)
normal_mode_rect = pygame.Rect(150, 250, 200, 50)
hard_mode_rect = pygame.Rect(150, 350, 200, 50)

screen = pygame.display.set_mode((500, 620))
pygame.display.set_caption("Python Tetris")

clock = pygame.time.Clock()

# 游戏状态：menu 或 playing
game_state = "menu"
game = None
GAME_UPDATE = pygame.USEREVENT
pygame.time.set_timer(GAME_UPDATE, 200)

while True:
	for event in pygame.event.get():
		if event.type == pygame.QUIT:
			pygame.quit()
			sys.exit()
		
		if game_state == "menu":
			if event.type == pygame.MOUSEBUTTONDOWN:
				mouse_pos = pygame.mouse.get_pos()
				if normal_mode_rect.collidepoint(mouse_pos):
					game = Game(game_mode='Normal')
					game_state = "playing"
				elif hard_mode_rect.collidepoint(mouse_pos):
					game = Game(game_mode='Hard')
					game_state = "playing"
		
		if game_state == "playing":
			if event.type == pygame.KEYDOWN:
				if game.game_over == True:
					game.game_over = False
					game.reset()
				if game.game_mode == 'Normal':
					if event.key == pygame.K_LEFT:
						game.move_left()
					if event.key == pygame.K_RIGHT:
						game.move_right()
					if event.key == pygame.K_DOWN:
						game.move_down()
						game.update_score(0, 1)
					if event.key == pygame.K_UP:
						game.rotate()
					if event.key == pygame.K_SPACE:
						game.hard_drop()
				elif game.game_mode == 'Hard':
					# Hard模式控制：AD键控制靠左的方块，左右键控制靠右的方块
					if len(game.current_blocks) >= 2:
						left_block = game.current_blocks[0]
						right_block = game.current_blocks[1]
						# 确保靠左的方块确实在左边
						left_tiles = left_block.get_cell_positions()
						right_tiles = right_block.get_cell_positions()
						left_avg = sum(t.column for t in left_tiles) / len(left_tiles)
						right_avg = sum(t.column for t in right_tiles) / len(right_tiles)
						if left_avg > right_avg:
							left_block, right_block = right_block, left_block
						
						if event.key == pygame.K_a:
							game.move_left(left_block)
						if event.key == pygame.K_d:
							game.move_right(left_block)
						if event.key == pygame.K_LEFT:
							game.move_left(right_block)
						if event.key == pygame.K_RIGHT:
							game.move_right(right_block)
						if event.key == pygame.K_UP:
							game.rotate(left_block)
						if event.key == pygame.K_RSHIFT:
							game.rotate(right_block)
			
			if event.type == GAME_UPDATE and game.game_over == False:
				game.move_down()

	# Drawing
	screen.fill(Colors.dark_blue)

	if game_state == "menu":
		screen.blit(menu_title, (200, 150, 50, 50))
		# 绘制Normal模式按钮
		pygame.draw.rect(screen, Colors.light_blue, normal_mode_rect, 0, 10)
		screen.blit(normal_mode_text, normal_mode_text.get_rect(centerx=normal_mode_rect.centerx,
			centery=normal_mode_rect.centery))
		# 绘制Hard模式按钮
		pygame.draw.rect(screen, Colors.light_blue, hard_mode_rect, 0, 10)
		screen.blit(hard_mode_text, hard_mode_text.get_rect(centerx=hard_mode_rect.centerx,
			centery=hard_mode_rect.centery))

	elif game_state == "playing":
		screen.blit(score_surface, (365, 20, 50, 50))
		screen.blit(next_surface, (375, 180, 50, 50))

		if game.game_over == True:
			screen.blit(game_over_surface, (320, 450, 50, 50))

		pygame.draw.rect(screen, Colors.light_blue, score_rect, 0, 10)
		score_value_surface = title_font.render(str(game.score), True, Colors.white)
		screen.blit(score_value_surface, score_value_surface.get_rect(centerx = score_rect.centerx,
			centery = score_rect.centery))
		pygame.draw.rect(screen, Colors.light_blue, next_rect, 0, 10)
		game.draw(screen)

	pygame.display.update()
	clock.tick(60)