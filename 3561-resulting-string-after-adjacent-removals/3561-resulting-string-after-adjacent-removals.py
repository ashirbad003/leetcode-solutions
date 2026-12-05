class Solution:
    def resultingString(self, s: str) -> str:
        st = []
        for c in s:
            if st and (abs(ord(c)-ord(st[-1])) == 1 or abs(ord(c)-ord(st[-1])) == 25):
                st.pop()
            else:
                st.append(c)
        return ''.join(st)