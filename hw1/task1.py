def max_drinkable_bottles(numBottles: int, numExchange: int) -> int:
    limit1 = 0 <= numBottles and numBottles <= 100
    limit2 = 2 <= numExchange and numExchange <= 100
    if not (limit1 or limit2):
        raise TypeError("numBottles/numExchange limit")

    newBottles = numBottles
    drinkable = True
    while drinkable:
        newBottles = newBottles // numExchange

        numBottles += newBottles

        leftoverEmtyBottles = newBottles % numExchange
        newBottles += leftoverEmtyBottles

        if newBottles == 0:
            drinkable = False

    return numBottles


tests = [{"input": [9, 3], "output": 13}, {"input": [15, 4], "output": 19}]


for test in tests:
    assert max_drinkable_bottles(test["input"][0], test["input"][1]) == test["output"]


print("Succesful completion!")
