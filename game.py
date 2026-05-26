from grid import Grid
from blocks import *
import random
import pygame

class Game:
	_music_started = False

	def __init__(self):
		self.grid = Grid()
		self.blocks = [IBlock(), JBlock(), LBlock(), OBlock(), SBlock(), TBlock(), ZBlock()]
		self.current_block = self.get_random_block()
		self.next_block = self.get_random_block()
		self.game_over = False
		self.score = 0
		self.rotate_sound = pygame.mixer.Sound("Sounds/rotate.ogg")
		self.clear_sound = pygame.mixer.Sound("Sounds/clear.ogg")

		if not Game._music_started:
			pygame.mixer.music.load("Sounds/music.ogg")
			pygame.mixer.music.play(-1)
			Game._music_started = True

	def update_score(self, lines_cleared, move_down_points):
		if lines_cleared == 1:
			self.score += 100
		elif lines_cleared == 2:
			self.score += 300
		elif lines_cleared == 3:
			self.score += 500
		self.score += move_down_points

	def get_random_block(self):
		if len(self.blocks) == 0:
			self.blocks = [IBlock(), JBlock(), LBlock(), OBlock(), SBlock(), TBlock(), ZBlock()]
		block = random.choice(self.blocks)
		self.blocks.remove(block)
		return block

	def move_left(self):
		self.current_block.move(0, -1)
		if self.block_inside() == False or self.block_fits() == False:
			self.current_block.move(0, 1)

	def move_right(self):
		self.current_block.move(0, 1)
		if self.block_inside() == False or self.block_fits() == False:
			self.current_block.move(0, -1)

	def move_down(self):
		self.current_block.move(1, 0)
		if self.block_inside() == False or self.block_fits() == False:
			self.current_block.move(-1, 0)
			self.lock_block()

	def hard_drop(self):
		while True:
			self.current_block.move(1, 0)
			if self.block_inside() == False or self.block_fits() == False:
				self.current_block.move(-1, 0)
				self.lock_block()
				break

	def get_ghost_drop_distance(self):
		distance = 0
		while True:
			self.current_block.move(1, 0)
			if self.block_inside() == False or self.block_fits() == False:
				self.current_block.move(-1, 0)
				break
			distance += 1
		self.current_block.move(-distance, 0)
		return distance

	def lock_block(self):
		tiles = self.current_block.get_cell_positions()
		for position in tiles:
			self.grid.grid[position.row][position.column] = self.current_block.id
		self.current_block = self.next_block
		self.next_block = self.get_random_block()
		rows_cleared = self.grid.clear_full_rows()
		if rows_cleared > 0:
			self.clear_sound.play()
			self.update_score(rows_cleared, 0)
		if self.block_fits() == False:
			self.game_over = True

	def reset(self):
		self.grid.reset()
		self.blocks = [IBlock(), JBlock(), LBlock(), OBlock(), SBlock(), TBlock(), ZBlock()]
		self.current_block = self.get_random_block()
		self.next_block = self.get_random_block()
		self.score = 0

	def block_fits(self):
		tiles = self.current_block.get_cell_positions()
		for tile in tiles:
			if self.grid.is_empty(tile.row, tile.column) == False:
				return False
		return True

	def rotate(self):
		self.current_block.rotate()
		if self.block_inside() == False or self.block_fits() == False:
			self.current_block.undo_rotation()
		else:
			self.rotate_sound.play()

	def block_inside(self):
		tiles = self.current_block.get_cell_positions()
		for tile in tiles:
			if self.grid.is_inside(tile.row, tile.column) == False:
				return False
		return True

	def draw(self, screen, offset_x=11, offset_y=11):
		self.grid.draw(screen, offset_x, offset_y)
		ghost_distance = self.get_ghost_drop_distance()
		if ghost_distance > 0:
			self.current_block.move(ghost_distance, 0)
			self.current_block.draw_ghost(screen, offset_x, offset_y)
			self.current_block.move(-ghost_distance, 0)
		self.current_block.draw(screen, offset_x, offset_y)

	def draw_next(self, screen, next_rect_x, next_rect_y):
		if self.next_block.id == 3:
			self.next_block.draw(screen, next_rect_x - 15, next_rect_y + 20)
		elif self.next_block.id == 4:
			self.next_block.draw(screen, next_rect_x - 15, next_rect_y + 10)
		else:
			self.next_block.draw(screen, next_rect_x, next_rect_y)
