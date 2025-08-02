from trie import Trie

class LongestCommonWord(Trie):

    def find_longest_common_word(self, strings) -> str:
        if not strings or not isinstance(strings, list):
            raise TypeError(
                f"Illegal argument for find_longest_common_word: steings = {strings} must be a list of strings"
            )
        common_word = []
        for char in strings[0]:
            for string in strings[1:]:
                if not string.startswith("".join(common_word) + char):
                    return "".join(common_word)
            common_word.append(char)
        return common_word.join("")

if __name__ == "__main__":
    # Тести
    trie = LongestCommonWord()
    strings = ["flower", "flow", "flight"]
    assert trie.find_longest_common_word(strings) == "fl"

    trie = LongestCommonWord()
    strings = ["interspecies", "interstellar", "interstate"]
    assert trie.find_longest_common_word(strings) == "inters"

    trie = LongestCommonWord()
    strings = ["dog", "racecar", "car"]
    assert trie.find_longest_common_word(strings) == ""
