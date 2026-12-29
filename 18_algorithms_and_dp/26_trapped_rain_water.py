"""Water held between bars after rain."""


def trapped_water(heights):
    left, right = 0, len(heights) - 1
    left_wall = right_wall = water = 0
    while left < right:
        if heights[left] < heights[right]:
            left_wall = max(left_wall, heights[left])
            water += left_wall - heights[left]
            left += 1
        else:
            right_wall = max(right_wall, heights[right])
            water += right_wall - heights[right]
            right -= 1
    return water


print(trapped_water([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]))
