import random


class RandomizedSet:
    def __init__(self):
        self.index_map = {}
        self.values = []

    def insert(self, val: int) -> bool:
        if val in self.index_map:
            return False

        self.values.append(val)
        self.index_map[val] = len(self.values) - 1
        return True

    def remove(self, val: int) -> bool:
        # can't remove anything if empty
        if len(self.values) == 0:
            return False

        if len(self.values) == 1:
            if val == self.values[0]:
                self.values.pop()
                del self.index_map[val]
                return True
            return False

        # can't remove if not present
        if val not in self.index_map:
            return False

        # swap the top value and our target value
        # then pop
        top_val = self.values[-1]
        top_val_index = len(self.values) - 1
        our_val_index = self.index_map[val]
        # swap
        self.values[-1], self.values[our_val_index] = (
            self.values[our_val_index],
            self.values[-1],
        )
        # pop
        self.values.pop()
        # swap indices
        self.index_map[top_val] = our_val_index
        del self.index_map[val]
        return True

    def getRandom(self) -> int:
        n = len(self.values)
        i = random.randint(0, n - 1)
        return self.values[i]
