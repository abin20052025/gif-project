import imageio.v2 as imageio
from PIL import Image

images = ["image1.png", "image2.png"]

frames = []

size = (500, 500)

for image in images:
    img = Image.open(image)
    img = img.resize(size)
    frames.append(img)

frames[0].save(
    "animation.gif",
    save_all=True,
    append_images=frames[1:],
    duration=500,
    loop=0
)

print("GIF created!")