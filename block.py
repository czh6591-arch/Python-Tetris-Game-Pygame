from colors import Colors
import pygame
from position import Position

class Block:
	def __init__(self, id):
		self.id = id
		self.cells = {}
		self.cell_size = 30
		self.row_offset = 0
		self.column_offset = 0
		self.rotation_state = 0
		self.colors = Colors.get_cell_colors()

	def move(self, rows, columns):
		self.row_offset += rows
		self.column_offset += columns

	def get_cell_positions(self):
		tiles = self.cells[self.rotation_state]
		moved_tiles = []
		for position in tiles:
			position = Position(position.row + self.row_offset, position.column + self.column_offset)
			moved_tiles.append(position)
		return moved_tiles

	def get_cell_positions_with_offset(self, extra_rows, extra_cols):
		tiles = self.cells[self.rotation_state]
		moved_tiles = []
		for position in tiles:
			position = Position(position.row + self.row_offset + extra_rows, position.column + self.column_offset + extra_cols)
			moved_tiles.append(position)
		return moved_tiles

	def rotate(self):
		self.rotation_state += 1
		if self.rotation_state == len(self.cells):
			self.rotation_state = 0

	def undo_rotation(self):
		self.rotation_state -= 1
		if self.rotation_state == -1:
			self.rotation_state = len(self.cells) - 1

	def draw(self, screen, offset_x, offset_y):
		tiles = self.get_cell_positions()
		for tile in tiles:
			tile_rect = pygame.Rect(offset_x + tile.column * self.cell_size, 
				offset_y + tile.row * self.cell_size, self.cell_size -1, self.cell_size -1)
			pygame.draw.rect(screen, self.colors[self.id], tile_rect)

	def draw_ghost(self, screen, offset_x, offset_y, extra_row_offset=0):
		tiles = self.get_cell_positions_with_offset(extra_row_offset, 0)
		for tile in tiles:
			tile_rect = pygame.Rect(offset_x + tile.column * self.cell_size, 
				offset_y + tile.row * self.cell_size, self.cell_size -1, self.cell_size -1)
			alpha = 64
			temp_surface = pygame.Surface((self.cell_size -1, self.cell_size -1), pygame.SRCALPHA)
			color = self.colors[self.id]
			temp_surface.fill((color[0], color[1], color[2], alpha))
			screen.blit(temp_surface, tile_rect.topleft)

	def draw_preview(self, screen, center_x, center_y, preview_size=20):
		tiles = self.cells[self.rotation_state]
		if not tiles:
			return
		
		min_row = min(t.row for t in tiles)
		max_row = max(t.row for t in tiles)
		min_col = min(t.column for t in tiles)
		max_col = max(t.column for t in tiles)
		
		width = (max_col - min_col + 1) * preview_size
		height = (max_row - min_row + 1) * preview_size
		
		start_x = center_x - width // 2
		start_y = center_y - height // 2
		
		for tile in tiles:
			rel_row = tile.row - min_row
			rel_col = tile.column - min_col
			tile_rect = pygame.Rect(
				start_x + rel_col * preview_size,
				start_y + rel_row * preview_size,
				preview_size - 1,
				preview_size - 1
			)
			pygame.draw.rect(screen, self.colors[self.id], tile_rect)
