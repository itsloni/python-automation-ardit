from pydub import AudioSegment

beat = AudioSegment.from_wav("beat.wav")
# Now let's apply a lowpass filter which removes higher frequences, it then makes teh output have more base or sound like it has more base

beat_low = beat.low_pass_filter(2000) # So frequencies above 2000 will be removed the 2000 is the frequency measuremnt.
beat_low.export("beat_low.wav") # the sound changes

beat_left = beat_low.pan(-1) # This is what we use to do the mono effect . so teh number in teh .pan() reps the speaker so -1 is sound will come from the left speaker. 1 is the right speaker, 0 is nothing will change and  then 0.7 etc whill have more to the right and vice versa
beat_left.export("beat_left.wav")