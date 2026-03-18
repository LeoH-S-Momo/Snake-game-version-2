from os import close

with open("highscore.text") as file:
    contents = file.read()
    print(contents)

with open("highscore.text", mode="a") as file:
    file.write("\nnot yet")
