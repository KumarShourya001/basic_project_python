#Emojii to Text

import demoji

text =f"""I will be your secret santa \N{FATHER CHRISTMAS} this year
The party im hosting for you is going to be lit\N{PISTOL} \N{FIRE}
A happiness of \N{VOLCANO} \N{VOLCANO} 
Have fun till then you \N{CLOWN FACE} ❤️❤️"""
print(text)
print()
print(demoji.findall(text))