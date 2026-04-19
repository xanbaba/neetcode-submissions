class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        position_speeds = []
        for i, pos in enumerate(position):
            position_speeds.append( (pos, speed[i]) )

        position_speeds.sort(key=lambda x: x[0], reverse=True)
        
        fleets = [
            (target - position_speeds[0][0]) / position_speeds[0][1]
        ]

        for i in range(1, len(position_speeds)):
            curr_position, curr_speed = position_speeds[i]
            curr_time = (target - curr_position) / curr_speed

            if curr_time <= fleets[-1]:
                continue
            
            fleets.append(curr_time)

           
                    
        return len(fleets)