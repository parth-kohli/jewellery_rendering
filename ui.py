from PIL import Image

def ask_user(images):

    for i,img in enumerate(images):
        Image.open(img).show()

    choice = int(input("Which render is best (0-4)? "))

    return choice