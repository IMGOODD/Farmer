def move_to(target_x, target_y):
	size = get_world_size()
	current_x = get_pos_x()
	current_y = get_pos_y()

	east_distance = (target_x - current_x) % size
	west_distance = (current_x - target_x) % size

	if east_distance <= west_distance:
		for _ in range(east_distance):
			move(East)
	else:
		for _ in range(west_distance):
			move(West)

	north_distance = (target_y - current_y) % size
	south_distance = (current_y - target_y) % size

	if north_distance <= south_distance:
		for _ in range(north_distance):
			move(North)
	else:
		for _ in range(south_distance):
			move(South)


def traverse_field(process_tile, entity):
	size = get_world_size()

	for y in range(size):
		for x in range(size):
			process_tile(entity)

			if x == size - 1:
				continue

			if y % 2 == 0:
				move(East)
			else:
				move(West)

		if y < size - 1:
			move(North)
