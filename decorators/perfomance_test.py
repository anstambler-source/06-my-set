from sum_two import is_sum_two1 ,is_sum_two2
from hand_made_decorator import my_tymer

@my_tymer
def perfomance_is_sum_two1(numbers, sum):
    return is_sum_two1(numbers, sum)

@my_tymer
def perfomance_is_sum_two2(numbers, sum):
    return is_sum_two2(numbers, sum)


if __name__ == '__main__':
    large_numbers = list(range(10_000))
    print(f'Testing with {len(large_numbers)} numbers')
    target_sum = 100_000

    # Testing is_sum_two1
    print(perfomance_is_sum_two1(large_numbers, target_sum))

    # Testing is_sum_two2
    print(perfomance_is_sum_two2(large_numbers, target_sum))