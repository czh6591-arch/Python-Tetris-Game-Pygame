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

	def rotate(self):
		self.rotation_state += 1
		if self.rotation_state == len(self.cells):
			self.rotation_state = 0

	def undo_rotation(self):
		self.rotation_state -= 1
		if self.rotation_state == -1:
			self.rotation_state = len(self.cells) - 1

	def draw(self, screen, offset_x, offset_y, opacity=255):
		tiles = self.get_cell_positions()
		color = self.colors[self.id]
		if opacity != 255:
			# 创建半透明表面
			temp_surface = pygame.Surface((self.cell_size -1, self.cell_size -1), pygame.SRCALPHA)
			temp_color = (*color, opacity)
			pygame.draw.rect(temp_surface, temp_color, temp_surface.get_rect())
			for tile in tiles:
				screen.blit(temp_surface, (offset_x + tile.column * self.cell_size, 
					offset_y + tile.row * self.cell_size))
		else:
			for tile in tiles:
				tile_rect = pygame.Rect(offset_x + tile.column * self.cell_size, 
					offset_y + tile.row * self.cell_size, self.cell_size -1, self.cell_size -1)
				pygame.draw.rect(screen, color, tile_rect)
