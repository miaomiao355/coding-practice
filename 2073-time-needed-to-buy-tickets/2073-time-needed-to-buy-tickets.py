from collections import deque
class Solution:
    def timeRequiredToBuy(self, tickets: list[int], k: int) -> int:
        time = 0
        queue = deque(enumerate(tickets))

        while queue:
            person_id, remaining = queue.popleft()
            if remaining > 1:
                queue.append((person_id, remaining-1))
                
            time += 1 
            if remaining == 1 and person_id == k:
                return time 
            
