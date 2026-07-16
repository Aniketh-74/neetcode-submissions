class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_string = ""

        for s in strs:
            count = 0
            for ch in s:
                count+=1
            encoded_string += f"{count}#{s}"
        return encoded_string

    def decode(self, s: str) -> List[str]:
        decode_string = []
        i = 0
        while(i<len(s)):
            j = i
            count = 0
            if s[i].isdigit():
                while s[j] != "#":
                    j+=1
                count = int(s[i:j])
                word = s[j+1: j+count+1]
                decode_string.append(word)
            i = j + count + 1
            
        return decode_string
