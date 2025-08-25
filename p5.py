class CircularPlaylist:
    def __init__(self, songs):
        if not songs:
            raise ValueError("Playlist cannot be empty.")
        self.songs = songs
        self._index = 0

    def __iter__(self):
        return self  # iterator is itself

    def __next__(self):
        song = self.songs[self._index]
        self._index = (self._index + 1) % len(self.songs)  # loop back
        return song
if __name__ == "__main__":
    playlist = ["Song A", "Song B", "Song C"]
    navigator = iter(CircularPlaylist(playlist))

    print("🎵 Playing 10 songs from circular playlist:")
    for i in range(10):  # manual stop after 10 iterations
        print(next(navigator))
