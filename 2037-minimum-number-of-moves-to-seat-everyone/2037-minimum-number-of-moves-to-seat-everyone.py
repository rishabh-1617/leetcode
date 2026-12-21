class Solution:
    def minMovesToSeat(self, seats: list[int], students: list[int]) -> int:
        
        seats.sort()
        students.sort()

        mn = 0

        for i in range(len(seats)):
            mn += abs(seats[i] - students[i])
        
        return mn