# To translate from a language to another in python we use the google trans library
from googletrans import Translator
import asyncio # We need this because googletrans updated its code base and defined google trans with asyncio


# First we create teh asyncio function where we would now use the googletrans. below is how to create the asyn function
#NOTE  for every asyncio function you create, you must call it at the end using asyncio.run(main)
async def main():
    # Then WE CREATE A GOOGLE TRANS object
    translator = Translator()
    # THEN WE USE THE translate method for the Translator class
    translation = await translator.translate("Oa mai oe?", dest="en") # it accepts 2 argument the word that needs to be translated and the dest="The language it is to be translated to"
    # Notice the await written? That is for that object and its method to wait until its gotten clear signal for the google translation server
    print(translation.text)

# Then remember we call the async function with below:

asyncio.run(main()) #  Now that how to Translate
