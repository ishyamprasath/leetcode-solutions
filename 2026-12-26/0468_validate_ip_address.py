class Solution:
    def validIPAddress(self, queryIP: str) -> str:
        parts = queryIP.split('.')
        if len(parts) == 4 and all(
            1 <= len(part) <= 3 and part.isascii() and part.isdecimal()
            and str(int(part)) == part and int(part) <= 255 for part in parts
        ):
            return 'IPv4'
        parts = queryIP.split(':')
        if len(parts) == 8 and all(
            1 <= len(part) <= 4 and all(c in '0123456789abcdefABCDEF' for c in part)
            for part in parts
        ):
            return 'IPv6'
        return 'Neither'
