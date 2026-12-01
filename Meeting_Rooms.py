# Given an array of meeting time interval objects consisting of start and end times [[start_1,end_1],[start_2,end_2],...] (start_i < end_i), determine if a person could add all meetings to their schedule without any conflicts. The intervals may be provided in any order.

# Note: (0,8),(8,10) is not considered a conflict at 8

# Example 1:

# Input: intervals = [(0,30),(5,10),(15,20)]

# Output: false
# Explanation:

# (0,30) and (5,10) will conflict
# (0,30) and (15,20) will conflict
# Example 2:

# Input: intervals = [(5,8),(9,15)]

# Output: true

#bu problemi nasil cozerdim? ornegin 3 tane interval var.
#o zaman tek tek bu intervallari gezerdim ama bunu yaparken
#ya bir intervalin sonu digerinin basindan kucuk olucak
#ya da o intervalin sonu digerinin baslangicindan buyukse o zaman
#o intervalin basi , diger intervalin sonundan buyuk olcak o zaman
# 0,5 6,10
# 25,30 10,20

#yani kisacasi end time in min i, start larin max indan kucuk ise sorun yok!!

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        n = len(intervals)
        for i in range(n):
            A = intervals[i]
            for j in range(i+1 ,n):
                B=intervals[j]
                if min(A.end, B.end) > max(A.start, B.start):
                    return False
        return True

#bu dongu sayesinde herhangir iki karsilastirma arasinda yanlis sonuc cikarsa direkt return olur
#ancak 
    # if min(A.end, B.end) < max(A.start, B.start):
    #         return True
    # return False

#seklinde yazsaydin o zaman herhangi iki karsilastirma sonucu dogruysa direkt return aldigin 
#icin diger karsilastirmalari kontorl etmeden return true yapmis olursun...