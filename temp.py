def c_to_f(celsius: float) -> float:
	"""Convert Celsius to Fahrenheit."""
	return celsius * 9.0 / 5.0 + 32.0


def main() -> None:
	s = input("Enter temperature in Celsius: ")
	try:
		c = float(s)
	except ValueError:
		print("Invalid input. Please enter a numeric value.")
		return
	f = c_to_f(c)
	print(f"{c}°C = {f:.2f}°F")


if __name__ == "__main__":
	main()

