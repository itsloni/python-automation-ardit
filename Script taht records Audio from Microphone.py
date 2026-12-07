import sounddevice #
from scipy.io.wavfile import write # The write is the function that writes the actual audio in an actual mp3 file

# First we define the parameters for the audio we want to genetrate

seconds = 7
fps = 44100 # The is teh common value used and teh unit is Hertz

# Now we start the recording

myrecording = sounddevice.rec(frames=seconds * fps, samplerate=fps, channels=1)
sounddevice.wait()

write("output.mp3", fps, myrecording)

