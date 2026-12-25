class Solution:
    def mostBooked(self, n: int, meetings: List[List[int]]) -> int:
        meetings.sort(key=lambda x : x[0])
        free_rooms = list(range(n))
        busy_rooms: list[tuple[int,int]] = []
        count = [0] * (n)
        for start, end in meetings:
            while busy_rooms and busy_rooms[0][0] <= start:
                _,room = heapq.heappop(busy_rooms)
                heapq.heappush(free_rooms, room)
            
            if free_rooms:
                room = heapq.heappop(free_rooms)
                heapq.heappush(busy_rooms, (end, room))
            else:
                end_time, room = heapq.heappop(busy_rooms)
                heapq.heappush(busy_rooms, (end_time + (end - start), room))

            count[room] += 1

        return count.index(max(count))
