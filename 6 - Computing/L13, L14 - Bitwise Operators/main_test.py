from main import *


def run_bitwise_tests():
    """Run the get_* bit tests without overwriting names."""
    run_cases = [
        (get_create_bits, 0b1000, 0b1010, True),
        (get_review_bits, 0b0100, 0b1001, False),
        (get_delete_bits, 0b0010, 0b0110, True),
        (get_edit_bits, 0b0001, 0b1110, False),
    ]

    submit_cases = run_cases + [
        (get_create_bits, 0b1000, 0b0111, False),
        (get_review_bits, 0b0100, 0b0110, True),
        (get_delete_bits, 0b0010, 0b1101, False),
        (get_edit_bits, 0b0001, 0b0011, True),
    ]

    def test_bits(func, perm_bit, user_permissions, expected_output):
        print("---------------------------------")
        print(f"Testing {func.__name__}")
        print(f"Inputs: {user_permissions:04b}")
        print(f"Expecting: {expected_output}")
        result = func(user_permissions) == perm_bit
        print(f"Actual:    {result}")
        if result == expected_output:
            print("Pass")
            return True
        print("Fail")
        return False

    test_cases = submit_cases
    if "__RUN__" in globals():
        test_cases = run_cases

    passed = failed = 0
    skipped = len(submit_cases) - len(test_cases)
    print("\n=== Bitwise Tests ===")
    for test_case in test_cases:
        correct = test_bits(*test_case)
        if correct:
            passed += 1
        else:
            failed += 1
    if failed == 0:
        print("============= PASS ==============")
    else:
        print("============= FAIL ==============")
    if skipped > 0:
        print(f"{passed} passed, {failed} failed, {skipped} skipped")
    else:
        print(f"{passed} passed, {failed} failed")


def run_guild_perms_tests():
    """Run the calculate_guild_perms tests."""
    run_cases = [
        (0b0001, 0b0010, 0b0001, 0b1011, 0b1011),
    ]

    submit_cases = run_cases + [
        (0b0000, 0b0000, 0b0000, 0b1011, 0b1011),
        (0b1001, 0b0010, 0b1101, 0b1011, 0b1111),
    ]

    def test_guild(input1, input2, input3, input4, expected_output):
        print("---------------------------------")
        print(f"Inputs: {input1}, {input2}, {input3}, {input4}")
        result = calculate_guild_perms(input1, input2, input3, input4)
        print(f"Expected: {expected_output}")
        print(f"Actual:   {result}")
        if result == expected_output:
            print("Pass")
            return True
        print("Fail")
        return False

    test_cases = submit_cases
    if "__RUN__" in globals():
        test_cases = run_cases

    passed = failed = 0
    skipped = len(submit_cases) - len(test_cases)
    print("\n=== Guild Perms Tests ===")
    for test_case in test_cases:
        correct = test_guild(*test_case)
        if correct:
            passed += 1
        else:
            failed += 1
    if failed == 0:
        print("============= PASS ==============")
    else:
        print("============= FAIL ==============")
    if skipped > 0:
        print(f"{passed} passed, {failed} failed, {skipped} skipped")
    else:
        print(f"{passed} passed, {failed} failed")


if __name__ == "__main__":
    run_bitwise_tests()
    run_guild_perms_tests()


