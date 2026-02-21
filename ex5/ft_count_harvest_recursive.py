def ft_count_harvest_recursive():
    n = int(input("Days until harvest: "))

    def recursive_helper(n):
        if n <= 0:
            return 
        recursive_helper(n - 1)
        print(f"Day",n)

    recursive_helper(n)

ft_count_harvest_recursive()