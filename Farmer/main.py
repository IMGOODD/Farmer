import field


MODE = "mixed"


def main():
	if MODE == "pumpkin":
		field.run_pumpkin()
	else:
		field.run_mixed()


if __name__ == "__main__":
	main()
