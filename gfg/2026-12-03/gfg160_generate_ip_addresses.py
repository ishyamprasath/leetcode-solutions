# GFG 160: https://www.geeksforgeeks.org/problems/generate-ip-addresses/1
class Solution:
    def generateIp(self, s):
        res = []
        def go(i, parts):
            if len(parts) == 4:
                if i == len(s):
                    res.append(".".join(parts))
                return
            for l in range(1, 4):
                if i + l > len(s):
                    break
                seg = s[i:i + l]
                if (len(seg) > 1 and seg[0] == "0") or int(seg) > 255:
                    continue
                go(i + l, parts + [seg])
        go(0, [])
        return res
