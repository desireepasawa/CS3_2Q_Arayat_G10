# Francesca Raymundo - Container Class (Playlist)

class Playlist:

    def __init__(self):
        self.songs = []

    # Adds a Song object to the playlist
    def add(self, song):
        self.songs.append(song)

    # Searches for a song using its title
    def getBy(self, title):
        for song in self.songs:
            if song.title.lower() == title.lower():
                return song
        return None

    # Returns all songs in the playlist
    def getAll(self):
        return self.songs

    # Removes a song using its title
    def removeBy(self, title):
        song = self.getBy(title)

        if song is not None:
            self.songs.remove(song)
            return True

        return False

    # Returns the number of songs
    def count(self):
        return len(self.songs)
