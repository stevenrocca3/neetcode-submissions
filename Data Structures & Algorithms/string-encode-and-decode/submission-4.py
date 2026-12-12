class Solution:

    def encode(self, strs: List[str]) -> str:
        # use a delimiter
        encoded_string = ""
        for string in strs:
            encoded_string += "".join(str(len(string))) + '#' + "".join(string)
        print(encoded_string)
        return encoded_string
            

    def decode(self, s: str) -> List[str]:
        res = []
        ch = 0
        # length = 14
        while ch < len(s):
            j = ch
            while s[j] != '#':
                j += 1
            if s[j] == '#':
                length = int(s[ch:j])
                res.append(s[j+1:j+length+1])
                ch = j + length + 1
        return res

