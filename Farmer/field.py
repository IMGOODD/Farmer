import crop
import movement


MAX_BLOCK_SIZE = 6


def get_block_size():
	world_size = get_world_size()

	if world_size < MAX_BLOCK_SIZE:
		return world_size

	return MAX_BLOCK_SIZE


def prepare_soil():
	if get_ground_type() != Grounds.Soil:
		till()


def prepare_grass():
	if get_ground_type() == Grounds.Soil and get_entity_type() == None:
		till()


def prepare_tile(entity, local_x, local_y):
	if entity == Entities.Carrot or entity == Entities.Pumpkin:
		prepare_soil()
	elif entity == Entities.Tree and (local_x + local_y) % 2 != 0:
		prepare_grass()


def process_current_tile(entity, local_x, local_y):
	prepare_tile(entity, local_x, local_y)
	return crop.process_tile(entity, local_x, local_y)


def get_local_x(step, local_y, width):
	if local_y % 2 == 0:
		return step

	return width - 1 - step


def process_pumpkin_block(start_x, start_y, block_size):
	all_ready = True

	for local_y in range(block_size):
		for step in range(block_size):
			local_x = get_local_x(step, local_y, block_size)
			movement.move_to(start_x + local_x, start_y + local_y)

			if not process_current_tile(
				Entities.Pumpkin,
				local_x,
				local_y
			):
				all_ready = False

	if all_ready:
		movement.move_to(start_x, start_y)
		harvest()


def process_block(start_x, start_y, width, height, entity):
	for local_y in range(height):
		for step in range(width):
			local_x = get_local_x(step, local_y, width)
			movement.move_to(start_x + local_x, start_y + local_y)
			process_current_tile(entity, local_x, local_y)


def get_mixed_crop(block_x, block_y):
	order = [
		Entities.Pumpkin,
		Entities.Tree,
		Entities.Carrot,
	]
	row_offset = block_y % 2
	return order[(block_x + row_offset) % len(order)]


def run_pumpkin():
	block_size = get_block_size()

	while True:
		process_pumpkin_block(0, 0, block_size)


def run_mixed():
	world_size = get_world_size()
	block_size = get_block_size()
	blocks_per_side = (world_size + block_size - 1) // block_size

	while True:
		for block_y in range(blocks_per_side):
			for block_x in range(blocks_per_side):
				start_x = block_x * block_size
				start_y = block_y * block_size
				width = block_size
				height = block_size

				if start_x + width > world_size:
					width = world_size - start_x

				if start_y + height > world_size:
					height = world_size - start_y

				entity = get_mixed_crop(block_x, block_y)

				if entity == Entities.Pumpkin and width == height:
					process_pumpkin_block(start_x, start_y, width)
				else:
					if entity == Entities.Pumpkin:
						entity = Entities.Carrot

					process_block(
						start_x,
						start_y,
						width,
						height,
						entity
					)
