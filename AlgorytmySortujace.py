import random
import time


def Partition(tab, start, stop):
    pivot = tab[stop]
    j = start
    for i in range(start, stop):
        if tab[i] < pivot:
            tab[j], tab[i] = tab[i], tab[j]
            j += 1
    tab[j], tab[stop] = tab[stop], tab[j]
    return j

def QuickSort(tab, start, stop):
    if start < stop:
        pivot_index = Partition(tab, start, stop)
        QuickSort(tab, start, pivot_index - 1)
        QuickSort(tab, pivot_index + 1, stop)

def ShellSort(tab):
    n = len(tab)
    gap = n // 2
    while gap > 0:
        for i in range(gap, n):
            temp = tab[i]
            j = i
            while j >= gap and tab[j - gap] > temp:
                tab[j] = tab[j - gap]
                j -= gap
            tab[j] = temp
        gap //= 2

def InsertionSort(tab, start, stop):
    for i in range(start + 1, stop + 1):
        key = tab[i]
        j = i - 1
        while j >= start and tab[j] > key:
            tab[j + 1] = tab[j]
            j -= 1
        tab[j + 1] = key


def QuickSortI(tab, start, stop, mini=10):
    if stop - start + 1 <= mini:
        InsertionSort(tab, start, stop)
    else:
        if start < stop:
            pivot_index = Partition(tab, start, stop)
            QuickSortI(tab, start, pivot_index - 1, mini)
            QuickSortI(tab, pivot_index + 1, stop, mini)


rozmiary = range(10000, 100001, 10000)

for n in rozmiary:
    tab = [random.randint(0, 100) for _ in range(n)]

    start_time = time.perf_counter()
    QuickSortI(tab, 0, len(tab) - 1)
    end_time = time.perf_counter()

    czas_trwania = end_time - start_time

    print("Rozmiar:", n, "| Czas:", czas_trwania, "s")