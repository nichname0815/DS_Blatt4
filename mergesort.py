import matplotlib.pyplot as plt

def mergesort(list_to_sort_by_merge):
    '''
    Die Funktion gibt list_to_sort_by_merge aufsteigend sortiert zurück.
    '''
    
    if (len(list_to_sort_by_merge) > 1):
        mid = len(list_to_sort_by_merge) // 2
        left_list = list_to_sort_by_merge[:mid]
        right_list = list_to_sort_by_merge[mid:]

        # rekursives Sortieren der beiden Hälften von list_to_sort_by_merge
        mergesort(left_list)
        mergesort(right_list)

        # Mergen der beiden sortierten Hälften von list_to_sort_by_merge
        l = 0
        r = 0
        i = 0

        while l < len(left_list) and r < len(right_list):
            if left_list[l] <= right_list[r]:
                list_to_sort_by_merge[i] = left_list[l]
                l += 1
            else:
                list_to_sort_by_merge[i] = right_list[r]
                r += 1
            i += 1

        while l < len(left_list):
            list_to_sort_by_merge[i] = left_list[l]
            l += 1
            i += 1

        while r < len(right_list):
            list_to_sort_by_merge[i] = right_list[r]
            r += 1
            i += 1

    return list_to_sort_by_merge


# Testfall
my_list = [54, 26, 93, 17, 77, 31, 44, 55, 20]
x = range(len(my_list))

plt.bar(x, my_list)
plt.xticks(x)
plt.xlabel("Reihenfolge")
plt.ylabel("Wert")
plt.title("Eingabe")
plt.show()

my_list = mergesort(my_list)
plt.bar(x, my_list)
plt.xticks(x)
plt.xlabel("Reihenfolge")
plt.ylabel("Wert")
plt.title("nach Sortierung mit mergesort")

plt.show()
