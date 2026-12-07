class Solution(object):
    def maxScore(self, cardPoints, k):
        if k == len(cardPoints):
            return sum(cardPoints)
        
        left_sum = sum(cardPoints[:k])
        max_sum = left_sum
        right_sum = 0
        right_index = len(cardPoints) - 1
        
        for i in range(k - 1, -1, -1):
            left_sum -= cardPoints[i]
            right_sum += cardPoints[right_index]
            right_index -= 1
            max_sum = max(max_sum, left_sum + right_sum)
            
        return max_sum

