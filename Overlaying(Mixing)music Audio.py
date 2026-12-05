from pydub import AudioSegment

sax_track = AudioSegment.from_wav("sax.wav")
beat_track = AudioSegment.from_wav("beat.wav")

# so the sax.wav track is about 2 times longer than teh beat.wav so we want to increase the length as shown below:
beat_track2 = beat_track * 2
beat_track2.export("longerbeat.wav") # noe we have an audio "longerbeat.wav" that is 2 times longer

#Now to overlay the 2 audios we simply use the '.overlay()' method.
mixed = beat_track.overlay(sax_track)
mixed.export("overlayedtrack.wav") # This then contains teh overlayed  sound

