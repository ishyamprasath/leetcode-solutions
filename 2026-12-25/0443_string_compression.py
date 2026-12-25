class Solution:
    def compress(self, chars: list[str]) -> int:
        read = write = 0
        while read < len(chars):
            char = chars[read]
            end = read + 1
            while end < len(chars) and chars[end] == char:
                end += 1
            chars[write] = char
            write += 1
            if end - read > 1:
                digits = str(end - read)
                chars[write:write + len(digits)] = digits
                write += len(digits)
            read = end
        return write
