# This involves processing music, audio files and mixing diff music tracks. also work on speech recognition part of audio.
# By processing we mean like (reversing audi, slicing the audio, looping the audio, volume changing and even silencing teh audio)

from pydub import AudioSegment

original = AudioSegment.from_wav("beat.wav")

print(type(original))
print(original)

# To reverse the audio we use the audio object method  '.reverse()'

reversed = original.reverse()
reversed.export("reveresed.wav") # This is how you save an audio back after converting it pt an AudioSegment object

# There are a lot of methods you can use from the AudioSegment . to see them all print(dir(original))

# You can cut the of a song by using slice list like: original[0:2000] '2000 milliseconds == 2seconds'
# To see the length of th esong you can do len(original)

# To nmerge 2 AUDIO FILES YOU CAN DO :
merged = original + reversed # This is how you merge audio files
merged.export("merged.wav") # This is how you export the merged file


