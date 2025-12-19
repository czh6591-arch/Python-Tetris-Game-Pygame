import pygame,sys
from game import Game
from colors import Colors

pygame.init()

title_font = pygame.font.Font(None, 40)
score_surface = title_font.render("Score", True, Colors.white)
next_surface = title_font.render("Next", True, Colors.white)
game_over_surface = title_font.render("GAME OVER", True, Colors.white)

# 标题界面文字
title_main = title_font.render("Python Tetris", True, Colors.white)
title_normal = title_font.render("Normal Mode", True, Colors.white)
title_hard = title_font.render("Hard Mode", True, Colors.white)

score_rect = pygame.Rect(320, 55, 170, 60)
next_rect = pygame.Rect(320, 215, 170, 180)
# 模式选择按钮
normal_rect = pygame.Rect(150, 250, 200, 50)
hard_rect = pygame.Rect(150, 350, 200, 50)

screen = pygame.display.set_mode((500, 620))
pygame.display.set_caption("Python Tetris")

clock = pygame.time.Clock()

game = Game()

# 游戏状态: 'title', 'playing'
game_state = 'title'
game_mode = 'normal'  # 'normal' or 'hard'

GAME_UPDATE = pygame.USEREVENT
pygame.time.set_timer(GAME_UPDATE, 200)

while True:
	for event in pygame.event.get():
		if event.type == pygame.QUIT:
			pygame.quit()
			sys.exit()
		if game_state == 'title':
			if event.type == pygame.MOUSEBUTTONDOWN:
				mouse_pos = pygame.mouse.get_pos()
				if normal_rect.collidepoint(mouse_pos):
					game_mode = 'normal'
					game_state = 'playing'
					game.reset('normal')
				if hard_rect.collidepoint(mouse_pos):
					game_mode = 'hard'
					game_state = 'playing'
					game.reset('hard')
		else:  # 'playing'
			if event.type == pygame.KEYDOWN:
				if game.game_over == True:
					game.game_over = False
					game.reset()
					game_state = 'title'
				if game_mode == 'normal':
					if event.key == pygame.K_LEFT and game.game_over == False:
						game.move_left()
					if event.key == pygame.K_RIGHT and game.game_over == False:
						game.move_right()
					if event.key == pygame.K_DOWN and game.game_over == False:
						game.move_down()
						game.update_score(0, 1)
					if event.key == pygame.K_UP and game.game_over == False:
						game.rotate()
					if event.key == pygame.K_SPACE and game.game_over == False:
						game.hard_drop()
				else:  # hard mode
					if event.key == pygame.K_a and game.game_over == False:
						game.move_left_a()
					if event.key == pygame.K_d and game.game_over == False:
						game.move_right_a()
					if event.key == pygame.K_LEFT and game.game_over == False:
						game.move_left_b()
					if event.key == pygame.K_RIGHT and game.game_over == False:
						game.move_right_b()
					if event.key == pygame.K_s and game.game_over == False:
						game.move_down_a()
						game.update_score(0, 1)
					if event.key == pygame.K_DOWN and game.game_over == False:
						game.move_down_b()
						game.update_score(0, 1)
					if event.key == pygame.K_w and game.game_over == False:
						game.rotate_a()
					if event.key == pygame.K_UP and game.game_over == False:
						game.rotate_b()
			if event.type == GAME_UPDATE and game.game_over == False:
				if game_mode == 'normal':
					game.move_down()
				else:
					game.move_down_both()

	# Drawing
	screen.fill(Colors.dark_blue)

	if game_state == 'title':
		# 绘制标题界面
		screen.blit(title_main, title_main.get_rect(centerx=screen.get_width()/2, centery=150))
		# 绘制 Normal 模式按钮
		pygame.draw.rect(screen, Colors.light_blue, normal_rect, 0, 10)
		screen.blit(title_normal, title_normal.get_rect(centerx=normal_rect.centerx, centery=normal_rect.centery))
		# 绘制 Hard 模式按钮
		pygame.draw.rect(screen, Colors.light_blue, hard_rect, 0, 10)
		screen.blit(title_hard, title_hard.get_rect(centerx=hard_rect.centerx, centery=hard_rect.centery))
	else:
		# 绘制游戏界面
		screen.blit(score_surface, (365, 20, 50, 50))
		screen.blit(next_surface, (375, 180, 50, 50))

		if game.game_over == True:
			screen.blit(game_over_surface, (320, 450, 50, 50))

		pygame.draw.rect(screen, Colors.light_blue, score_rect, 0, 10)
		score_value_surface = title_font.render(str(game.score), True, Colors.white)
		screen.blit(score_value_surface, score_value_surface.get_rect(centerx = score_rect.centerx, 
			centery = score_rect.centery))
		pygame.draw.rect(screen, Colors.light_blue, next_rect, 0, 10)
		game.draw(screen, game_mode)

	pygame.display.update()
	clock.tick(60)