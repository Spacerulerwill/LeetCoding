from dataclasses import dataclass


@dataclass
class Node:
    connections: dict[str, Node]
    end: bool = False


class Trie:
    def __init__(self):
        self.root = Node({}, False)

    def insert(self, word: str) -> None:
        cur = self.root
        for idx, char in enumerate(word):
            if char in cur.connections:
                cur = cur.connections[char]
            else:
                new = Node({})
                cur.connections[char] = new
                cur = new
        cur.end = True

    def search(self, word: str) -> bool:
        cur = self.root
        for char in word:
            if char in cur.connections:
                cur = cur.connections[char]
            else:
                return False
        return cur.end

    def startsWith(self, prefix: str) -> bool:
        cur = self.root
        for char in prefix:
            if char in cur.connections:
                cur = cur.connections[char]
            else:
                return False
        return True


if __name__ == "__main__":
    trie = Trie()
    trie.insert("apple")
    assert trie.search("apple") == True
    assert trie.search("app") == False
    assert trie.startsWith("app") == True
    trie.insert("app")
    assert trie.search("app") == True
