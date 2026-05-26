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
		self.score = 0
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

	# ---------- New: hard drop ----------
	def hard_drop(self):
		"""Drop the current block to the lowest valid position and lock it."""
		rows_dropped = 0
		while True:
			self.current_block.move(1, 0)
			if self.block_inside() and self.block_fits():
				rows_dropped += 1
			else:
				self.current_block.move(-1, 0)
				break
		self.lock_block()
		return rows_dropped

	# ---------- New: ghost (drop preview) ----------
	def _get_ghost_row_offset(self):
		"""Return the row_offset the block would have when landed."""
		original_row = self.current_block.row_offset
		while True:
			self.current_block.move(1, 0)
			if not (self.block_inside() and self.block_fits()):
				self.current_block.move(-1, 0)
				break
		ghost_row = self.current_block.row_offset
		self.current_block.row_offset = original_row
		return ghost_row

	def draw_ghost(self, screen, offset_x, offset_y):
		"""Draw the current block's ghost (landing position) at 25% opacity."""
		if self.game_over:
			return
		original_row = self.current_block.row_offset
		self.current_block.row_offset = self._get_ghost_row_offset()
		self.current_block.draw(screen, offset_x, offset_y, ghost=True)
		self.current_block.row_offset = original_row

	# ---------- Drawing ----------
	def draw_next_block(self, screen, center_x, center_y):
		"""Draw the next-block preview centered at (center_x, center_y)."""
		tiles = self.next_block.get_cell_positions()
		min_col = min(t.column for t in tiles)
		max_col = max(t.column for t in tiles)
		min_row = min(t.row for t in tiles)
		max_row = max(t.row for t in tiles)
		block_w = (max_col - min_col + 1) * self.next_block.cell_size
		block_h = (max_row - min_row + 1) * self.next_block.cell_size
		cell = self.next_block.cell_size
		offset_x = center_x - block_w / 2 - min_col * cell
		offset_y = center_y - block_h / 2 - min_row * cell
		self.next_block.draw(screen, int(offset_x), int(offset_y))

	def draw(self, screen, offset_x=11, offset_y=11,
	         next_center_x=None, next_center_y=None):
		self.grid.draw(screen, offset_x, offset_y)
		if not self.game_over:
			self.draw_ghost(screen, offset_x, offset_y)
		self.current_block.draw(screen, offset_x, offset_y)
		if next_center_x is not None and next_center_y is not None:
			self.draw_next_block(screen, next_center_x, next_center_y)
