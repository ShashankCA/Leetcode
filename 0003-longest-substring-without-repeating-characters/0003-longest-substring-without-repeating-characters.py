class Solution(object):
    def lengthOfLongestSubstring(self, s):
        my_dict = {}
        n = len(s)
        left = 0
        right = 0
        maxi = 0

        while right < n:
            if s[right] in my_dict and my_dict[s[right]] >= left:
                left = my_dict[s[right]] + 1
            my_dict[s[right]] = right
            maxi = max(maxi, right - left + 1)
            right += 1

        return maxi



        