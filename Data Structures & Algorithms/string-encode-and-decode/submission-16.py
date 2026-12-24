class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_string = []
        for i in strs:
            num = len(i)
            encoded_string.append(str(num)+"#"+i)
        print("".join(encoded_string))
        return "".join(encoded_string)


    def decode(self, s: str) -> List[str]:
        strs = []
        i = 0
        while i < len(s):
            j = i
            while s[j] != "#":
                j+=1
            decode_num = s[i:j]

            strs.append(s[j+1:j+1+int(decode_num)])

            i = j+1+int(decode_num)
        return strs