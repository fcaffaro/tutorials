# Given a sequence of boxes with dimension (L, W, H), you need to find the maximum height of a stack of boxes
# given the constraint that a box i can be on top of a box j if and only if: Li < Lj and Wi < Wj
#
import numpy as np

def box_stacking(boxes):
    heights = [boxes[i][2] for i in range(len(boxes))]
    prev = [-1] * len(boxes)

    for i, box in enumerate(boxes):
        L, W, H = box
        # save height and indices of boxes that can be stacked on top of the current one
        sub_ind = [(heights[j], j) for j,x in enumerate(boxes) if x[0] < L and x[1] < W]
        # sub_heights = [heights[j] for j in sub_ind]
        ind_max_height = max(sub_ind, default=(0,-1))

        heights[i] = ind_max_height[0] + H
        prev[i] = ind_max_height[1]

    ind = np.argmax(heights)
    res = []
    while ind >= 0:
        res.append(boxes[ind])
        ind = prev[ind]

    return res[::-1]

if __name__ == '__main__':
    boxes = [(1,2,2), (1,5,4), (2,3,2), (2,4,1), (3,6,2), (4,5,3)]
    x = box_stacking(boxes)