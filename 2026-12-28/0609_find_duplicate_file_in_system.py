from collections import defaultdict

class Solution:
    def findDuplicate(self, paths: list[str]) -> list[list[str]]:
        by_content = defaultdict(list)
        for entry in paths:
            directory, *files = entry.split()
            for file in files:
                name, content = file[:-1].split('(', 1)
                by_content[content].append(f'{directory}/{name}')
        return [group for group in by_content.values() if len(group) > 1]
