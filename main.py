# Desiree Pasawa - Main Program
from raymundo import Playlist
from muneer_munnilakath import Song

playlist = Playlist()

while True:
    print("\nMusic Playlist")
    print("1. Add Song")
    print("2. Get Song")
    print("3. Get All Songs")
    print("4. Remove Song")
    print("5. Count Songs")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        title = input("Enter song title: ")
        artist = input("Enter artist: ")
        album = input("Enter album: ")
        duration = input("Enter duration: ")
        language = input("Enter language: ")

        song = Song(title, artist, album, duration, language)
        playlist.add(song)
        print("Song added successfully!")

    elif choice == "2":
        title = input("Enter song title: ")
        song = playlist.getBy(title)

        if song:
            print("Song found:", song)
            print("Album:", song.album)
            print("Duration:", song.duration)
            print("Language:", song.language)
        else:
            print("Song not found.")

    elif choice == "3":
        print("\nYour Playlist:")
        for song in playlist.getAll():
            print(song)

    elif choice == "4":
        title = input("Enter song title to remove: ")

        if playlist.removeBy(title):
            print("Song removed successfully!")
        else:
            print("Song not found.")

    elif choice == "5":
        print("Total songs:", playlist.count())

    elif choice == "6":
        print("Goodbye!")
        break

    else:
        print("Invalid choice. Please try again.")

