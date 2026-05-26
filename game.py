from grid import Grid
from blocks import *
import random
import pygame

class Game:
	def __init__(self):
		self.grid = Grid()
		self.blocks = [IBlock(), JBlock(), LBlock(), OBlock(), SBlock(), TBlock(), ZBlock()]
		self.current_block = self.get_random_block()
		self.next_block = self.get_random_block()
		self.game_over = False
		self.can_restart = False
		self.score = 0
		self.rotate_sound = pygame.mixer.Sound("Sounds/rotate.ogg")
		self.clear_sound = pygame.mixer.Sound("Sounds/clear.ogg")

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
			if self.block_inside() == False or self.block_fits() == False:
				self.current_block.move(-1, 0)
				break
			drop_distance += 1
		self.update_score(0, drop_distance)
		self.lock_block()

	def ghost_position(self):
		saved_row = self.current_block.row_offset
		saved_col = self.current_block.column_offset
		while True:
			self.current_block.move(1, 0)
			if self.block_inside() == False or self.block_fits() == False:
				self.current_block.move(-1, 0)
				break
		ghost_row = self.current_block.row_offset
		self.current_block.row_offset = saved_row
		self.current_block.column_offset = saved_col
		return ghost_row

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
			self.can_restart = False

	def reset(self):
		self.grid.reset()
		self.blocks = [IBlock(), JBlock(), LBlock(), OBlock(), SBlock(), TBlock(), ZBlock()]
		self.current_block = self.get_random_block()
		self.next_block = self.get_random_block()
		self.score = 0
		self.game_over = False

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

	def ghost_draw(self, screen, offset_x=11, offset_y=11):
		ghost_row = self.ghost_position()
		saved_row = self.current_block.row_offset
		self.current_block.row_offset = ghost_row
		tiles = self.current_block.get_cell_positions()
		color = self.current_block.colors[self.current_block.id]
		ghost_surface = pygame.Surface((self.current_block.cell_size - 1, self.current_block.cell_size - 1), pygame.SRCALPHA)
		ghost_color = (color[0], color[1], color[2], 64)
		pygame.draw.rect(ghost_surface, ghost_color, (0, 0, self.current_block.cell_size - 1, self.current_block.cell_size - 1))
		for tile in tiles:
			tile_rect = pygame.Rect(
				offset_x + tile.column * self.current_block.cell_size,
				offset_y + tile.row * self.current_block.cell_size,
				self.current_block.cell_size - 1,
				self.current_block.cell_size - 1
			)
			screen.blit(ghost_surface, tile_rect.topleft)
		self.current_block.row_offset = saved_row

	def draw(self, screen, offset_x=11, offset_y=11, preview_x=321, preview_y=220):
		self.ghost_draw(screen, offset_x, offset_y)
		self.grid.draw(screen, offset_x, offset_y)
		self.current_block.draw(screen, offset_x, offset_y)

		# Center next block in preview panel using bounding box
		tiles = self.next_block.get_cell_positions()
		if tiles:
			min_col = min(t.column for t in tiles)
			max_col = max(t.column for t in tiles)
			min_row = min(t.row for t in tiles)
			max_row = max(t.row for t in tiles)
			block_w = (max_col - min_col + 1) * self.next_block.cell_size
			block_h = (max_row - min_row + 1) * self.next_block.cell_size
			draw_x = preview_x + (110 - block_w) // 2 - min_col * self.next_block.cell_size
			draw_y = preview_y + (180 - block_h) // 2 - min_row * self.next_block.cell_size
			self.next_block.draw(screen, draw_x, draw_y)
