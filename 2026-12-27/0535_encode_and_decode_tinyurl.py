class Codec:
    def __init__(self):
        self.urls = []

    def encode(self, longUrl: str) -> str:
        key = len(self.urls)
        self.urls.append(longUrl)
        return f'https://tinyurl.com/{key}'

    def decode(self, shortUrl: str) -> str:
        key = int(shortUrl.rsplit('/', 1)[1])
        return self.urls[key]
