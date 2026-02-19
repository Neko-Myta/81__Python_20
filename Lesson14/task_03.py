
def get_count_eveb(n):
    count = 0
    for i in range(1, n + 1):
        if i % 2 == 0:
            count += 1
    return count


print(get_count_eveb(6))
print(get_count_eveb(10))
print(get_count_eveb(120))
