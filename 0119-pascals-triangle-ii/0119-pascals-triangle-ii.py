class Solution(object):
    def getRow(self, rowIndex):
        """
        :type rowIndex: int
        :rtype: List[int]
        """
        ##pascal's triangle formula:
        ##next_element = previous element×(rowIndex−position+1) / position 
        row = [1]
        for _ in range(rowIndex):
            row = [left + right for left, right in zip([0]+row, row+[0])]
        return row 