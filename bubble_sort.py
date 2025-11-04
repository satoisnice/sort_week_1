import random

def make_case(n):
    return random.sample(range(n), n)

def swap_if_needed(seq, i, j):
    if (i < j and seq[j] < seq[i]) or (i < j and seq[j] < seq[i]):
        seq[i], seq[j] = seq[j], seq[i]
        return True
    return False

def bubble_sort_1(seq): # bubble sort
    for j in range(len(seq)): #optionall len(seq) -1. Doens tmatter
        for i in range(0, len(seq) -1):
            swap_if_needed(seq, i, i + 1)
    # NOT FINISHED YET

def bubble_sort_2(seq): 
    for j in range(len(seq) -1, 1, -1):
        for i in range(0, j):
            swap_if_needed(seq, i, i + 1)


def bubble_sort_3(seq): 
    for j in range(len(seq) -1, 1, -1):
        did_swap = False
        for i in range(0, j):
            if swap_if_needed(seq, i, i + 1):
                did_swap = True
        if not did_swap:
            return

lst = make_case(20)
print(lst)
bubble_sort_1(lst)
print(lst)