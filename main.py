def add(a, b):
    return a + b

if __name__ == "__main__":
    print(f"2 + 3 = {add(2, 3)}")
    assert add(2, 3) == 5
    assert add(-1, 1) == 0
    print("All tests passed!")
