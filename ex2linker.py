class SongNode:
    def __init__(self, title, artist):
        self.title = title
        self.artist = artist
        self.next = None
class MusicPlaylist:
    def __init__(self):
        self.head = None
    def add_song_to_end(self, title, artist):
        new_song = SongNode(title, artist)
        if self.head is None:
            self.head = new_song
            print(f"'{title}' added as the first song.")
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_song
        print(f"'{title}' added to the end of the playlist.")
    def add_song_to_start(self, title, artist):
        new_song = SongNode(title, artist)
        new_song.next = self.head
        self.head = new_song
        print(f"'{title}' added to the beginning of the playlist.")
    def delete_song(self, title):
        current = self.head
        prev = None
        while current:
            if current.title.lower() == title.lower():
                if prev:
                    prev.next = current.next
                else:
                    self.head = current.next
                print(f"'{title}' has been deleted from the playlist.")
                return
            prev = current
            current = current.next
        print(f"'{title}' not found in the playlist.")
    def display_playlist(self):
        if not self.head:
            print("Playlist is empty.")
            return
        print("\n Current Playlist:")
        current = self.head
        while current:
            print(f"- {current.title} by {current.artist}")
            current = current.next
    def search_song(self, title):
        current = self.head
        while current:
            if current.title.lower() == title.lower():
                print(f"'{title}' is in the playlist (Artist: {current.artist}).")
                return
            current = current.next
        print(f"'{title}' not found in the playlist.")
    def count_songs(self):
        count = 0
        current = self.head
        while current:
            count += 1
            current = current.next
        print(f"Total songs in playlist: {count}")
if __name__ == "__main__":
    playlist = MusicPlaylist()
    playlist.add_song_to_end("Let It Be", "The Beatles")
    playlist.add_song_to_end("Bohemian Rhapsody", "Queen")
    playlist.add_song_to_start("Imagine", "John Lennon")
    playlist.add_song_to_end("Hey Jude", "The Beatles")
    playlist.display_playlist()
    playlist.count_songs()
    playlist.search_song("Bohemian Rhapsody")
    playlist.search_song("Yesterday")
    playlist.delete_song("Imagine")
    playlist.delete_song("Nothing Else Matters")
    playlist.display_playlist()
    playlist.count_songs()
                                         
