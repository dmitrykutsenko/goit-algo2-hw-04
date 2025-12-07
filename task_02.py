class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False
        self.value = None


class Trie:
    def __init__(self):
        self.root = TrieNode()

    def put(self, word, value=None):
        """Додає слово в Trie з опціональним значенням"""
        if not isinstance(word, str):
            raise TypeError("Word must be a string")

        node = self.root
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.is_end = True
        node.value = value

    def keys(self):
        """Повертає всі слова, що зберігаються в Trie"""
        result = []

        def dfs(node, prefix):
            if node.is_end:
                result.append(prefix)
            for char, child in node.children.items():
                dfs(child, prefix + char)

        dfs(self.root, "")
        return result


class Homework(Trie):
    def count_words_with_suffix(self, pattern) -> int:
        if not isinstance(pattern, str):
            raise TypeError("Pattern must be a string")
        return sum(1 for word in self.keys() if word.endswith(pattern))

    def has_prefix(self, prefix) -> bool:
        if not isinstance(prefix, str):
            raise TypeError("Prefix must be a string")

        node = self.root
        for char in prefix:
            if char not in node.children:
                return False
            node = node.children[char]
        return True


if __name__ == "__main__":
    trie = Homework()
    words = ["apple", "application", "banana", "cat"]
    for i, word in enumerate(words):
        trie.put(word, i)

    # Перевірка кількості слів, що закінчуються на заданий суфікс
    assert trie.count_words_with_suffix("e") == 1  # apple
    assert trie.count_words_with_suffix("ion") == 1  # application
    assert trie.count_words_with_suffix("a") == 1  # banana
    assert trie.count_words_with_suffix("at") == 1  # cat

    # Перевірка наявності префікса
    assert trie.has_prefix("app") is True  # apple, application
    assert trie.has_prefix("bat") is False
    assert trie.has_prefix("ban") is True  # banana
    assert trie.has_prefix("ca") is True  # cat

    print("Усі тести пройдено успішно ✅")

"""
if __name__ == "__main__":
    trie = Homework()

    # Користувач вводить слова
    words = input("Введіть слова через пробіл: ").split()
    for i, word in enumerate(words):
        trie.put(word, i)

    # Перевірка суфікса
    pattern = input("Введіть суфікс для пошуку: ")
    print("Кількість слів із суфіксом:", trie.count_words_with_suffix(pattern))

    # Перевірка префікса
    prefix = input("Введіть префікс для пошуку: ")
    print("Чи існує слово з таким префіксом?:", trie.has_prefix(prefix))
"""