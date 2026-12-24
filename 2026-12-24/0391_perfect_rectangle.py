class Solution:
    def isRectangleCover(self, rectangles: list[list[int]]) -> bool:
        corners = set()
        area = 0
        left = min(r[0] for r in rectangles)
        bottom = min(r[1] for r in rectangles)
        right = max(r[2] for r in rectangles)
        top = max(r[3] for r in rectangles)
        for x1, y1, x2, y2 in rectangles:
            area += (x2 - x1) * (y2 - y1)
            for corner in ((x1, y1), (x1, y2), (x2, y1), (x2, y2)):
                if corner in corners:
                    corners.remove(corner)
                else:
                    corners.add(corner)
        return area == (right - left) * (top - bottom) and corners == {
            (left, bottom), (left, top), (right, bottom), (right, top)
        }
