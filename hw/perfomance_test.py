from hw.sum_two import is_sum_two1 ,is_sum_two2, is_sum_two3

if __name__ == '__main__':
    large_numbers = list(range(10000))
    print(f'Testing with {len(large_numbers)} numbers')
    target_sum = 20000

    # Testing is_sum_two1
    print(is_sum_two1(large_numbers, target_sum))

    # Testing is_sum_two2
    print(is_sum_two2(large_numbers, target_sum))

    # Testing is_sum_two3
    print(is_sum_two3(large_numbers, target_sum))