'''The string "PAYPALISHIRING" is written in a zigzag pattern on a given number of rows like this: (you may want to display this pattern in a fixed font for better legibility)

P   A   H   N
A P L S I I G
Y   I   R
And then read line by line: "PAHNAPLSIIGYIR"'''
class Solution(object):
    def convert(self, s, numRows):
        """
        :type s: str
        :type numRows: int
        :rtype: str
        """
        if numRows == 1:
            return s
        row=[""]*numRows
        cur_row=0
        dre=1
        for ch in s:
            row[cur_row]+=ch
            if cur_row==0:
                dre=1
            elif cur_row==numRows-1:
                dre=-1
            cur_row += dre
        return "".join(row)
        