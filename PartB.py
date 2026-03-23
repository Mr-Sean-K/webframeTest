import unittest
import random
from PartA import *

class TestPartA(unittest.TestCase):
    def setUp(self):
        self.song1 = Song("Bambi", "Kojaque", 2024)
        self.song2 = Song("Woof", "Kojaque", 2024)
        self.song3 = Song("Fat Ronaldo", "Kojaque", 2024)

        self.album = Album("Phantom of the Afters", "Kojaque", 2024, [])
        self.artist = Artist("Kojaque", "17/11/1995", "Ireland", [], [])
        self.playlist = Playlist("My Playlist", [self.song1, self.song2, self.song3])

    # 1) instance checks (4 tests)
    def test_artist_is_instance_of_artist(self):
        self.assertIsInstance(self.artist, Artist)

    def test_song_is_instance_of_song(self):
        self.assertIsInstance(self.song1, Song)

    def test_album_is_instance_of_album(self):
        self.assertIsInstance(self.album, Album)

    def test_playlist_is_instance_of_playlist(self):
        self.assertIsInstance(self.playlist, Playlist)

    # 2) NOT instance checks (4 tests)
    def test_artist_is_not_instance_of_song(self):
        self.assertNotIsInstance(self.artist, Song)

    def test_song_is_not_instance_of_album(self):
        self.assertNotIsInstance(self.song1, Album)

    def test_album_is_not_instance_of_playlist(self):
        self.assertNotIsInstance(self.album, Playlist)

    def test_playlist_is_not_instance_of_artist(self):
        self.assertNotIsInstance(self.playlist, Artist)

    # 3) identity tests (2 tests)
    def test_identical_objects(self):
        same = self.song1
        self.assertIs(self.song1, same)

    def test_unidentical_but_similar_objects(self):
        # different title but same artist and year
        similar_song = Song("London Lido", "Kojaque", 2024)
        self.assertIsNot(self.song1, similar_song)
        self.assertIsNot(self.song1.title, similar_song.title)
        self.assertEqual(self.song1.artist, similar_song.artist)
        self.assertEqual(self.song1.year, similar_song.year)

    # 4) add_song and add_album method tests (4 tests)
    def test_artist_add_song(self):
        self.assertEqual(len(self.artist.songs), 0)
        self.artist.add_song("Ballad of Jackie Dandelion", "Kojaque", 2024)
        self.assertEqual(len(self.artist.songs), 1)
        self.assertIsInstance(self.artist.songs[0], Song)
        self.assertEqual(self.artist.songs[0].title, "Ballad of Jackie Dandelion")

    def test_artist_add_album(self):
        self.assertEqual(len(self.artist.albums), 0)
        self.artist.add_album([], "Phantom of the Afters", "Kojaque", 2024)
        self.assertEqual(len(self.artist.albums), 1)
        self.assertIsInstance(self.artist.albums[0], Album)
        self.assertEqual(self.artist.albums[0].title, "Phantom of the Afters")

    def test_album_add_song(self):
        self.assertEqual(len(self.album.songs), 0)
        self.album.add_song("Covent Gardens", 2024)
        self.assertEqual(len(self.album.songs), 1)
        self.assertIsInstance(self.album.songs[0], Song)
        self.assertEqual(self.album.songs[0].title, "Covent Gardens")
        self.assertEqual(self.album.songs[0].artist, "Kojaque")

    def test_playlist_add_song(self):
        self.assertEqual(len(self.playlist.songs), 3)
        self.playlist.add_song(self.song1)
        self.assertEqual(len(self.playlist.songs), 4)
        self.assertIs(self.playlist.songs[-1], self.song1)

    # 5) playlist sorting and shuffle tests (3 tests)
    def test_sort_playlist_ascending(self):
        p = Playlist("Sort ASC", [
            Song("Bambi", "Kojaque", 2024),
            Song("Woof", "Kojaque", 2024),
            Song("Ballad of Jackie Dandelion", "Kojaque", 2024),
        ])
        p.sort_playlist("ASC")
        titles = [s.title for s in p.songs]
        self.assertEqual(titles, ["Ballad of Jackie Dandelion", "Bambi", "Woof"])

    def test_sort_playlist_descending(self):
        p = Playlist("Sort DES", [
            Song("Bambi", "Kojaque", 2024),
            Song("Woof", "Kojaque", 2024),
            Song("Ballad of Jackie Dandelion", "Kojaque", 2024),
        ])
        p.sort_playlist("DES")
        titles = [s.title for s in p.songs]
        self.assertEqual(titles, ["Woof", "Bambi", "Ballad of Jackie Dandelion"])

    def test_shuffle_playlist(self):
        p = Playlist("Shuffle", [self.song1, self.song2, self.song3])

        # use a fixed seed so shuffle behavior is repeatable in this test
        random.seed(123)
        expected = p.songs[:]
        random.shuffle(expected)

        random.seed(123)
        p.shuffle_playlist()
        self.assertEqual(p.songs, expected)


if __name__ == "__main__":
    unittest.main()