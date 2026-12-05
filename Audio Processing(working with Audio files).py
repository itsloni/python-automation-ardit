# This involves processing music, audio files and mixing diff music tracks. also work on speech recognition part of audio.
# By processing we mean like (reversing audi, slicing the audio, looping the audio, volume changing and even silencing teh audio)

from pydub import AudioSegment

original = AudioSegment.from_wav("beat.wav")

print(type(original))
print(original)

# To reverse the audio we use the audio object method  '.reverse()'

reversed = original.reverse()
reversed.export("reveresed.wav") # This is how you save an audio back after converting it pt an AudioSegment object
reversed = reversed + 20 # This line here is exactly how you can increase the volume by 20 decibels


# There are a lot of methods you can use from the AudioSegment . to see them all print(dir(original))

# You can cut the of a song by using slice list like: original[0:2000] '2000 milliseconds == 2seconds'
# To see the length of the song you can do len(original)

# To merge 2 AUDIO FILES YOU CAN DO :
merged = original + reversed # This is how you merge audio files
merged.export("merged.wav") # This is how you export the merged file

# so imagine you want to add like a silence inside an audio you simply merge that audio with AudioSegment.silent(the number of milliseconds of silence you want) example:
merged2 = original + AudioSegment.silent(1000) + reversed
merged2.export("silenced.wav") # you will note that the 3 seconds of the original plus the 3 seconds of the reversed plus the 1 second of the silent audio increases the merged audio length to 7 seconds long

# Interestingly you can use multiplication like merged2 = original * 2 + AudioSegment.silent(1000) + reversed
# what that does is it multiplies the original by 2 so it like you are merging 2 original audio each and then 1 sec silence and then the reversed audio.




