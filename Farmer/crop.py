def process_tile(entity, local_x=0, local_y=0):
	if entity == Entities.Grass:
		return process_grass()
	elif entity == Entities.Bush:
		return process_bush()
	elif entity == Entities.Carrot:
		return process_carrot()
	elif entity == Entities.Tree:
		return process_tree(local_x, local_y)
	elif entity == Entities.Pumpkin:
		return process_pumpkin()

	return False


def process_grass():
	if get_entity_type() != Entities.Grass:
		return False

	if can_harvest():
		harvest()

	return True


def process_bush():
	current = get_entity_type()

	if current == Entities.Bush:
		if can_harvest():
			harvest()
			plant(Entities.Bush)
		return True

	plant(Entities.Bush)
	return False


def process_carrot():
	current = get_entity_type()

	if current == Entities.Carrot:
		if can_harvest():
			harvest()
			plant(Entities.Carrot)
		return True

	plant(Entities.Carrot)
	return False


def process_tree(local_x, local_y):
	should_plant_tree = (local_x + local_y) % 2 == 0
	current = get_entity_type()

	if not should_plant_tree:
		return process_grass()

	if current == Entities.Tree:
		if can_harvest():
			harvest()
			plant(Entities.Tree)
		return True

	plant(Entities.Tree)
	return False


def process_pumpkin():
	current = get_entity_type()

	if current == Entities.Dead_Pumpkin:
		plant(Entities.Pumpkin)
		return False

	if current != Entities.Pumpkin:
		plant(Entities.Pumpkin)
		return False

	return can_harvest()
