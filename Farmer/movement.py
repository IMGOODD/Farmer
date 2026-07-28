import crop

def traverse_field(process_tile, entity):
	size = get_world_size()
	for y in range(size):
		for x in range(size):
			process_tile(entity)
			move(East)
		move(North)
			
