import random

class Artist:
    def __init__(self, name, DoB, country, albums, songs):
        self.name = name
        self.DoB = DoB
        self.country = country
        self.albums = albums
        self.songs = songs

    def add_album(self, album, title, artist, year):
        newAlbum = Album(title, artist, year, album)
        self.albums.append(newAlbum)

    def add_song(self, title, artist, year):
        newSong = Song(title, artist, year)
        self.songs.append(newSong)

    def display_info(self):
        print("Artist Name: " + self.name)
        print("Date of Birth: " + self.DoB)
        print("Country: " + self.country)
        print("Albums: ")
        for album in self.albums:
            print(album.title)
            print(album.artist)
            print(album.year)
            print(album.songs)
        print("Songs: ")
        for song in self.songs:
            print(song.title)
            print(song.artist)
            print(song.year)

class Song:
    def __init__(self, title, artist, year):
        self.title = title
        self.artist = artist
        self.year = year

    def display_info(self):
        print("Title: " + self.title)
        print("Artist: " + self.artist)
        print("Year: " + self.year)

class Album:
    def __init__(self, title, artist, year, songs):
        self.title = title
        self.artist = artist
        self.year = year
        self.songs = songs

    def add_song(self, song, year):
        newSong = Song(song, self.artist, year)
        self.songs.append(newSong)

    def display_info(self):
        print("Title: " + self.title)
        print("Artist: " + self.artist)
        print("Year: " + self.year)
        print("Songs: ")
        for song in self.songs:
            print(song.title)

class Playlist:
    def __init__(self, title, songs):
        self.title = title
        self.songs = songs

    def add_song(self, song):
        self.songs.append(song)


    def print_all_songs(self):
        for song in self.songs:
            print("Song Title: " + song.title)
            print("Artist: " + song.artist)
            print("Year: " + str(song.year))
            print("-------------------------")

    def sort_playlist(self, order):
        if order == "ASC":
            print("Sorting in ascending order")
            self.songs = sorted(self.songs, key=lambda song: song.title)
        if order == "DES":
            print("Sorting in descending order")
            self.songs = sorted(self.songs, key=lambda song: song.title, reverse=True)
    
    def shuffle_playlist(self):
        print("Shuffling playlist")
        random.shuffle(self.songs)

kojaque = Artist("Kojaque", DoB="17/11/1995", country="Ireland", albums=[], songs=[])
phantomOfTheAfters = Album("Phantom of the Afters", "Kojaque", 2024, [])

bambi = Song("Bambi", "Kojaque", 2024)
woof = Song("Woof", "Kojaque", 2024)
fat_ronaldo = Song("Fat Ronaldo", "Kojaque", 2024)
phantomOfTheAfters.add_song(bambi, 2024)
phantomOfTheAfters.add_song(woof, 2024)
phantomOfTheAfters.add_song(fat_ronaldo, 2024)

balladOfJackieDandelion = Song("Ballad of Jackie Dandelion", "Kojaque", 2024)
kojaque.add_song(balladOfJackieDandelion, "Kojaque", 2024)
kojaque.add_album(phantomOfTheAfters, "Phantom of the Afters", "Kojaque", 2024)

myPlaylist = Playlist("My Playlist", [])
myPlaylist.add_song(bambi)
myPlaylist.add_song(woof)
myPlaylist.add_song(fat_ronaldo)
myPlaylist.add_song(balladOfJackieDandelion)
print("Initial Playlist: ")
myPlaylist.print_all_songs()

print("Sorted Playlist: ")
myPlaylist.sort_playlist("ASC")
myPlaylist.print_all_songs()
myPlaylist.sort_playlist("DES")
myPlaylist.print_all_songs()

print("Shuffled Playlist: ")
myPlaylist.shuffle_playlist()
myPlaylist.print_all_songs()