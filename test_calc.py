import calc

def test_average():
	asert calc.average([1, 2, 3]) == 2.0
	asert calc.average([10, 20]) == 15.0