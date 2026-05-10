class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        max_len = len(strs[0])
        max_len_idx = 0
        for idx, word in enumerate(strs):
            if len(word) <= max_len:
                max_word = strs[idx]
                max_len = len(word)
                max_len_idx = idx

        max_repeated_letters = ''
        for idx, letter in enumerate(max_word):
            letter_in_all_words = True
            for word in strs:
                if letter != word[idx]:
                    letter_in_all_words = False
            if letter_in_all_words:
                max_repeated_letters += letter
            else:
                break

        return max_repeated_letters
