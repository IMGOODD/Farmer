import movement
import crop

def main():
	clear()
	while True:
		movement.traverse_field(
			crop.process_tile,
			Entities.Grass
		
		)

if __name__ == "__main__" :
	main()
