
class Solution(object):
    def carFleet(self, target, position, speed):

        cars = sorted(zip(position, speed), reverse=True)

        stack = []

        for pos, spd in cars:

            distance = target - pos

            if not stack:
                stack.append((distance, spd))

            else:
                prev_dist, prev_speed = stack[-1]

                # Compare arrival times without floats
                if distance * prev_speed > prev_dist * spd:
                    stack.append((distance, spd))

        return len(stack)
