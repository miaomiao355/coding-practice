from collections import deque
class Solution:
    def countStudents(self, students: list[int], sandwiches: list[int]) -> int:
        queue = deque(students)
        count = 0

        while count < len(queue):
            if queue[0] == sandwiches[0]:
                queue.popleft()
                sandwiches.pop(0)
                count = 0
            elif queue[0] != sandwiches[0]:
                student = queue.popleft()
                queue.append(student)
                count += 1

        return count