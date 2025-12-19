from grid import Grid
from blocks import *
import random
import pygame

class Game:
	def __init__(self):
		self.grid = Grid()
		self.blocks = [IBlock(), JBlock(), LBlock(), OBlock(), SBlock(), TBlock(), ZBlock()]
		self.current_block = self.get_random_block()
		self.current_block_b = None  # 第二个方块（仅 Hard 模式）
		self.next_block = self.get_random_block()
		self.next_block_b = None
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

	def lock_block_both(self):
		# 锁定两个方块（仅 Hard 模式）
		tiles_a = self.current_block.get_cell_positions()
		for position in tiles_a:
			self.grid.grid[position.row][position.column] = self.current_block.id

		tiles_b = self.current_block_b.get_cell_positions()
		for position in tiles_b:
			self.grid.grid[position.row][position.column] = self.current_block_b.id

		# 获取新方块
		self.current_block = self.next_block
		self.current_block_b = self.next_block_b
		self.next_block = self.get_random_block()
		self.next_block_b = self.get_random_block()

		# 调整新方块的初始位置，确保它们不会重叠
		self.adjust_initial_block_positions()

		rows_cleared = self.grid.clear_full_rows()
		if rows_cleared > 0:
			self.clear_sound.play()
			self.update_score(rows_cleared, 0)

		# 检查新方块是否能放置
		if not self.block_fits() or not self.block_fits(self.current_block_b):
			self.game_over = True

	def reset(self, mode='normal'):
		self.grid.reset()
		self.blocks = [IBlock(), JBlock(), LBlock(), OBlock(), SBlock(), TBlock(), ZBlock()]
		self.current_block = self.get_random_block()
		self.current_block_b = None
		self.next_block = self.get_random_block()
		self.next_block_b = None
		self.score = 0

		# 如果是 Hard 模式，立即初始化第二个方块
		if mode == 'hard':
			self.current_block_b = self.get_random_block()
			self.adjust_initial_block_positions()
			self.next_block_b = self.get_random_block()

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

	def hard_drop(self):
		# 立即下落到最低位置
		while True:
			self.current_block.move(1, 0)
			if not self.block_inside() or not self.block_fits():
				self.current_block.move(-1, 0)
				break
		# 锁定方块
		self.lock_block()

	def block_inside(self):
		tiles = self.current_block.get_cell_positions()
		for tile in tiles:
			if self.grid.is_inside(tile.row, tile.column) == False:
				return False
		return True

	def get_ghost_block(self, block):
		# 创建方块的副本用于计算投影位置
		block_classes = [IBlock, JBlock, LBlock, OBlock, SBlock, TBlock, ZBlock]
		# 根据方块ID找到对应的类
		ghost_class = None
		for cls in block_classes:
			if cls().id == block.id:
				ghost_class = cls
				break

		if ghost_class is None:
			return None

		ghost = ghost_class()
		ghost.row_offset = block.row_offset
		ghost.column_offset = block.column_offset
		ghost.rotation_state = block.rotation_state

		# 模拟方块下落直到碰撞
		while True:
			ghost.move(1, 0)
			if not self.block_inside(ghost) or not self.block_fits(ghost):
				ghost.move(-1, 0)
				break
		return ghost

	def block_inside(self, block=None):
		if block is None:
			block = self.current_block
		tiles = block.get_cell_positions()
		for tile in tiles:
			if self.grid.is_inside(tile.row, tile.column) == False:
				return False
		return True

	def block_fits(self, block=None):
		if block is None:
			block = self.current_block
		tiles = block.get_cell_positions()
		for tile in tiles:
			if self.grid.is_empty(tile.row, tile.column) == False:
				return False
		return True

	def draw(self, screen, game_mode='normal'):
		self.grid.draw(screen)

		if game_mode == 'normal':
			# 绘制投影方块
			ghost_block = self.get_ghost_block(self.current_block)
			ghost_block.draw_ghost(screen, 11, 11)
			# 绘制当前方块
			self.current_block.draw(screen, 11, 11)

			if self.next_block.id == 3:
				self.next_block.draw(screen, 255, 290)
			elif self.next_block.id == 4:
				self.next_block.draw(screen, 255, 280)
			else:
				self.next_block.draw(screen, 270, 270)
		else:  # hard mode
			# 初始化第二个方块（如果还没有）
			if self.current_block_b is None:
				self.current_block_b = self.get_random_block()
				# 调整第二个方块的初始位置，确保不与第一个方块重叠
				self.adjust_initial_block_positions()
			if self.next_block_b is None:
				self.next_block_b = self.get_random_block()

			# 绘制两个方块的投影
			ghost_block_a = self.get_ghost_block(self.current_block)
			ghost_block_a.draw_ghost(screen, 11, 11)
			ghost_block_b = self.get_ghost_block(self.current_block_b)
			ghost_block_b.draw_ghost(screen, 11, 11)

			# 绘制两个方块
			self.current_block.draw(screen, 11, 11)
			self.current_block_b.draw(screen, 11, 11)

	def adjust_initial_block_positions(self):
		# 调整两个方块的初始位置，确保它们不会重叠
		while self.blocks_overlap():
			# 如果重叠，将第二个方块向右移动
			self.current_block_b.move(0, 1)
			# 如果移动到边界，尝试向左移动
			if not self.block_inside(self.current_block_b):
				self.current_block_b.move(0, -5)  # 向左移动多个位置
				# 再次检查是否在边界内
				if not self.block_inside(self.current_block_b):
					self.current_block_b.move(0, 3)  # 重置到默认位置


	# Hard 模式专用方法
	def move_left_a(self):
		# 移动左侧方块（AD键）
		self.current_block.move(0, -1)
		if not self.block_inside(self.current_block) or not self.block_fits(self.current_block) or self.blocks_overlap():
			self.current_block.move(0, 1)

	def move_right_a(self):
		# 移动左侧方块（AD键）
		self.current_block.move(0, 1)
		if not self.block_inside(self.current_block) or not self.block_fits(self.current_block) or self.blocks_overlap():
			self.current_block.move(0, -1)

	def move_left_b(self):
		# 移动右侧方块（左右键）
		self.current_block_b.move(0, -1)
		if not self.block_inside(self.current_block_b) or not self.block_fits(self.current_block_b) or self.blocks_overlap():
			self.current_block_b.move(0, 1)

	def move_right_b(self):
		# 移动右侧方块（左右键）
		self.current_block_b.move(0, 1)
		if not self.block_inside(self.current_block_b) or not self.block_fits(self.current_block_b) or self.blocks_overlap():
			self.current_block_b.move(0, -1)

	def move_down_a(self):
		# 加速左侧方块下落（S键）
		self.current_block.move(1, 0)
		if not self.block_inside(self.current_block) or not self.block_fits(self.current_block) or self.blocks_overlap():
			self.current_block.move(-1, 0)
		# 检查是否落地
		if self.is_block_landed(self.current_block):
			# 如果只有一个方块落地，暂时不锁定，等待另一个方块也落地
			pass

	def move_down_b(self):
		# 加速右侧方块下落（下键）
		self.current_block_b.move(1, 0)
		if not self.block_inside(self.current_block_b) or not self.block_fits(self.current_block_b) or self.blocks_overlap():
			self.current_block_b.move(-1, 0)
		# 检查是否落地
		if self.is_block_landed(self.current_block_b):
			# 如果只有一个方块落地，暂时不锁定，等待另一个方块也落地
			pass

	def move_down_both(self):
		# 两个方块同时下落（自动下落）
		self.current_block.move(1, 0)
		self.current_block_b.move(1, 0)

		# 检查碰撞
		if not self.block_inside(self.current_block) or not self.block_fits(self.current_block):
			self.current_block.move(-1, 0)
		if not self.block_inside(self.current_block_b) or not self.block_fits(self.current_block_b):
			self.current_block_b.move(-1, 0)

		# 检查两个方块是否都落地
		if self.is_block_landed(self.current_block) and self.is_block_landed(self.current_block_b):
			self.lock_block_both()

	def rotate_a(self):
		# 旋转左侧方块（W键）
		self.current_block.rotate()
		if not self.block_inside(self.current_block) or not self.block_fits(self.current_block) or self.blocks_overlap():
			self.current_block.undo_rotation()
		else:
			self.rotate_sound.play()

	def rotate_b(self):
		# 旋转右侧方块（上键）
		self.current_block_b.rotate()
		if not self.block_inside(self.current_block_b) or not self.block_fits(self.current_block_b) or self.blocks_overlap():
			self.current_block_b.undo_rotation()
		else:
			self.rotate_sound.play()

	def blocks_overlap(self):
		# 检查两个方块是否重叠
		tiles_a = self.current_block.get_cell_positions()
		tiles_b = self.current_block_b.get_cell_positions()

		for tile_a in tiles_a:
			for tile_b in tiles_b:
				if tile_a.row == tile_b.row and tile_a.column == tile_b.column:
					return True
		return False

	def is_block_landed(self, block):
		# 检查方块是否落地
		block.move(1, 0)
		landed = not (self.block_inside(block) and self.block_fits(block))
		block.move(-1, 0)
		return landed