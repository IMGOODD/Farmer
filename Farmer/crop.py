def process_tile(entity):
	if entity == Entities.Grass:
		process_grass()
	elif entity == Entities.Bush:
		process_bush()
		
def process_grass():
	current = get_entity_type()

	if current != Entities.Grass:
		return

	if can_harvest():
		harvest()
		
def process_bush():
	current = get_entity_type()
	
	plant(Entities.Bush)
	
	if current != Entities.Bush:
		return
		
	if can_harvest():
		harvest()
		plant(Entities.Bush)
