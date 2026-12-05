# This involves processing music, audio files and mixing diff music tracks. also work on speech recognition part of audio.
# By processing we mean like (reversing audi, slicing the audio, looping the audio, volume changing and even silencing teh audio)

from pydub import AudioSegment

original = AudioSegment.from_wav("beat.wav")

print(type(original))
print(original)

# To reverse the audio we use the audio object method  '.reverse()'

reversed = original.reverse()
reversed.export("reveresed.wav") # This is how you save an audio back after converting it pt an AudioSegment object



