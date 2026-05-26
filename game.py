from grid import Grid
from blocks import *
import random
import pygame

class Game:
	def __init__(self, play_sounds=True):
		self.grid = Grid()
		self.blocks = [IBlock(), JBlock(), LBlock(), OBlock(), SBlock(), TBlock(), ZBlock()]
		self.current_block = self.get_random_block()
		self.next_block = self.get_random_block()
		self.game_over = False
		self.score = 0
		self.play_sounds = play_sounds

		if play_sounds:
			self.rotate_sound = pygame.mixer.Sound("Sounds/rotate.ogg")
			self.clear_sound = pygame.mixer.Sound("Sounds/clear.ogg")
			pygame.mixer.music.load("Sounds/music.ogg")
			pygame.mixer.music.play(-1)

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
		drop_distance = 0
		while True:
			self.current_block.move(1, 0)
			if not self.block_inside() or not self.block_fits():
				self.current_block.move(-1, 0)
				break
			drop_distance += 1
		self.update_score(0, drop_distance)
		self.lock_block()

	def get_ghost_row_offset(self):
		original_offset = self.current_block.row_offset
		while True:
			self.current_block.row_offset += 1
			if not self.block_inside() or not self.block_fits():
				self.current_block.row_offset -= 1
				break
		ghost_offset = self.current_block.row_offset
		self.current_block.row_offset = original_offset
		return ghost_offset

	def lock_block(self):
		tiles = self.current_block.get_cell_positions()
		for position in tiles:
			self.grid.grid[position.row][position.column] = self.current_block.id
		self.current_block = self.next_block
		self.next_block = self.get_random_block()
		rows_cleared = self.grid.clear_full_rows()
		if rows_cleared > 0:
			if self.play_sounds:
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
			if self.play_sounds:
				self.rotate_sound.play()

	def block_inside(self):
		tiles = self.current_block.get_cell_positions()
		for tile in tiles:
			if self.grid.is_inside(tile.row, tile.column) == False:
				return False
		return True

	def draw(self, screen, offset_x=0, offset_y=0):
		self.grid.draw(screen, offset_x + 11, offset_y + 11)

		ghost_row = self.get_ghost_row_offset()
		self.current_block.draw_ghost(screen, offset_x + 11, offset_y + 11, ghost_row)
		self.current_block.draw(screen, offset_x + 11, offset_y + 11)

		if self.next_block.id == 3:
			self.next_block.draw(screen, offset_x + 255, offset_y + 290)
		elif self.next_block.id == 4:
			self.next_block.draw(screen, offset_x + 255, offset_y + 280)
		else:
			self.next_block.draw(screen, offset_x + 270, offset_y + 270)
