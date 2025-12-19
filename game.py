from grid import Grid
from blocks import *
import random
import pygame

class Game:
	def __init__(self, game_mode='Normal'):
		self.grid = Grid()
		self.blocks = [IBlock(), JBlock(), LBlock(), OBlock(), SBlock(), TBlock(), ZBlock()]
		self.current_block = self.get_random_block()
		self.next_block = self.get_random_block()
		self.game_mode = game_mode
		self.game_over = False
		self.score = 0
		self.rotate_sound = pygame.mixer.Sound("Sounds/rotate.ogg")
		self.clear_sound = pygame.mixer.Sound("Sounds/clear.ogg")
		# Hard模式相关
		self.current_blocks = []
		self.next_blocks = []
		if game_mode == 'Hard':
			self.current_blocks = [self.get_random_block(), self.get_random_block()]
			# 调整两个方块的初始位置，避免重叠
			self.current_blocks[0].move(0, 1)  # 左方块
			self.current_blocks[1].move(0, 6)  # 右方块
			self.next_blocks = [self.get_random_block(), self.get_random_block()]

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

	def get_ghost_block(self, block):
		# 创建方块的副本用于计算投影
		ghost = self.copy_block(block)
		# 尽可能向下移动
		while True:
			ghost.move(1, 0)
			if not self.block_inside(ghost) or not self.block_fits(ghost):
				ghost.move(-1, 0)
				break
		return ghost

	def copy_block(self, block):
		# 复制一个方块对象
		if isinstance(block, IBlock):
			copied = IBlock()
		elif isinstance(block, JBlock):
			copied = JBlock()
		elif isinstance(block, LBlock):
			copied = LBlock()
		elif isinstance(block, OBlock):
			copied = OBlock()
		elif isinstance(block, SBlock):
			copied = SBlock()
		elif isinstance(block, TBlock):
			copied = TBlock()
		elif isinstance(block, ZBlock):
			copied = ZBlock()
		copied.row_offset = block.row_offset
		copied.column_offset = block.column_offset
		copied.rotation_state = block.rotation_state
		return copied

	def hard_drop(self):
		# 硬降机制
		if self.game_mode == 'Normal':
			while True:
				self.current_block.move(1, 0)
				if not self.block_inside() or not self.block_fits():
					self.current_block.move(-1, 0)
					break
			self.lock_block()
		# Hard模式没有硬降机制

	def get_random_block(self):
		if len(self.blocks) == 0:
			self.blocks = [IBlock(), JBlock(), LBlock(), OBlock(), SBlock(), TBlock(), ZBlock()]
		block = random.choice(self.blocks)
		self.blocks.remove(block)
		return block

	def move_left(self, block=None):
		if self.game_mode == 'Normal':
			block = self.current_block
		if block:
			block.move(0, -1)
			if not self.block_inside(block) or not self.block_fits(block):
				block.move(0, 1)

	def move_right(self, block=None):
		if self.game_mode == 'Normal':
			block = self.current_block
		if block:
			block.move(0, 1)
			if not self.block_inside(block) or not self.block_fits(block):
				block.move(0, -1)

	def move_down(self):
		if self.game_mode == 'Normal':
			self.current_block.move(1, 0)
			if not self.block_inside() or not self.block_fits():
				self.current_block.move(-1, 0)
				self.lock_block()
		elif self.game_mode == 'Hard':
			# Hard模式：两个方块同时下落
			for block in self.current_blocks:
				block.move(1, 0)
				if not self.block_inside(block) or not self.block_fits(block):
					block.move(-1, 0)
					# 检查是否两个方块都落地
					if self.are_both_blocks_locked():
						self.lock_both_blocks()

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

	def are_both_blocks_locked(self):
		# 检查Hard模式下两个方块是否都无法继续下落
		for block in self.current_blocks:
			block.move(1, 0)
			if self.block_inside(block) and self.block_fits(block):
				block.move(-1, 0)
				return False
			block.move(-1, 0)
		return True

	def lock_both_blocks(self):
		# Hard模式下锁定两个方块
		for block in self.current_blocks:
			tiles = block.get_cell_positions()
			for position in tiles:
				# 确保位置在网格范围内再赋值
				if self.grid.is_inside(position.row, position.column):
					self.grid.grid[position.row][position.column] = block.id
		# 更新为下一组方块
		self.current_blocks = []
		# 重新生成新方块并正确初始化位置
		block1 = self.next_blocks[0]
		block2 = self.next_blocks[1]
		# 重置方块到初始位置
		# 注意：不同方块类型可能有不同的初始位置，需要重新初始化
		from blocks import IBlock, JBlock, LBlock, OBlock, SBlock, TBlock, ZBlock
		block_types = {1: IBlock, 2: JBlock, 3: LBlock, 4: OBlock, 5: SBlock, 6: TBlock, 7: ZBlock}
		# 创建新的方块实例，确保初始位置正确
		new_block1 = block_types[block1.id]()
		new_block2 = block_types[block2.id]()
		# 调整位置避免重叠
		new_block1.move(0, 1)  # 左方块
		new_block2.move(0, 6)  # 右方块
		self.current_blocks = [new_block1, new_block2]
		# 生成新的下一组方块
		self.next_blocks = [self.get_random_block(), self.get_random_block()]
		rows_cleared = self.grid.clear_full_rows()
		if rows_cleared > 0:
			self.clear_sound.play()
			self.update_score(rows_cleared, 0)
		# 检查新方块是否适合
		for block in self.current_blocks:
			tiles = block.get_cell_positions()
			for tile in tiles:
				if not self.grid.is_inside(tile.row, tile.column):
					self.game_over = True
					break
			if not self.block_fits(block):
				self.game_over = True
				break

	def reset(self):
		self.grid.reset()
		self.blocks = [IBlock(), JBlock(), LBlock(), OBlock(), SBlock(), TBlock(), ZBlock()]
		self.current_block = self.get_random_block()
		self.next_block = self.get_random_block()
		self.current_blocks = []
		self.next_blocks = []
		if self.game_mode == 'Hard':
			self.current_blocks = [self.get_random_block(), self.get_random_block()]
			# 调整两个方块的初始位置，避免重叠
			self.current_blocks[0].move(0, 1)  # 左方块
			self.current_blocks[1].move(0, 6)  # 右方块
			self.next_blocks = [self.get_random_block(), self.get_random_block()]
		self.score = 0
		self.game_over = False

	def block_fits(self, block=None):
		if self.game_mode == 'Normal' and not block:
			block = self.current_block
		if not block:
			return True
		tiles = block.get_cell_positions()
		for tile in tiles:
			# 首先检查位置是否在网格内
			if not self.grid.is_inside(tile.row, tile.column):
				return False
			if not self.grid.is_empty(tile.row, tile.column):
				return False
		# Hard模式下还要检查两个方块是否重叠
		if self.game_mode == 'Hard':
			for other_block in self.current_blocks:
				if other_block != block:
					other_tiles = other_block.get_cell_positions()
					for tile1 in tiles:
						for tile2 in other_tiles:
							if tile1.row == tile2.row and tile1.column == tile2.column:
								return False
		return True

	def rotate(self, block=None):
		if self.game_mode == 'Normal':
			block = self.current_block
		if block:
			block.rotate()
			if not self.block_inside(block) or not self.block_fits(block):
				block.undo_rotation()
			else:
				self.rotate_sound.play()

	def block_inside(self, block=None):
		if self.game_mode == 'Normal' and not block:
			block = self.current_block
		if not block:
			return True
		tiles = block.get_cell_positions()
		for tile in tiles:
			if not self.grid.is_inside(tile.row, tile.column):
				return False
		return True

	def draw(self, screen):
		self.grid.draw(screen)
		if self.game_mode == 'Normal':
			# 绘制投影方块
			ghost_block = self.get_ghost_block(self.current_block)
			ghost_block.draw(screen, 11, 11, 100)
			# 绘制当前方块
			self.current_block.draw(screen, 11, 11)
			# 绘制下一个方块
			if self.next_block.id == 3:
				self.next_block.draw(screen, 255, 290)
			elif self.next_block.id == 4:
				self.next_block.draw(screen, 255, 280)
			else:
				self.next_block.draw(screen, 270, 270)
		elif self.game_mode == 'Hard':
			# Hard模式：绘制两个方块的投影
			for block in self.current_blocks:
				ghost_block = self.get_ghost_block(block)
				ghost_block.draw(screen, 11, 11, 100)
			# 绘制两个当前方块
			for block in self.current_blocks:
				block.draw(screen, 11, 11)