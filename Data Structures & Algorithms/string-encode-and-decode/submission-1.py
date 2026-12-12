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
        string = ''
        ch = 0
        # length = 14
        while ch < len(s):
            if s[ch] == '#':
                for i in range(1, length + 1):
                    ch += 1
                    string += s[ch]
                res.append(string)
                ch += 1
            else:
                length = int(s[ch])
                # 5#Hello5#World 
                string = ''
                ch += 1
        return res

