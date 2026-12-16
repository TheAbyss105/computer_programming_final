from io import BytesIO
import requests
import numpy as np
import time
from PIL import Image, UnidentifiedImageError
import turtle as dryhippo

#pyturtle defs
wn = dryhippo.Screen()
dryhippo.tracer(0)
dryhippo.speed(0)
dryhippo.colormode(255)


#FUNCTION DEFINITIONS





def matrix_sequencing(matrix):
    dryhippo.clear()

    
    for y, row in enumerate(matrix):
        for x, colorRGB in enumerate(row):
            dryhippo.goto(((x + 1) * (200 / grid_size[0])) - 200, 170 - (y * (200 / grid_size[1])))
            pixel(tuple(colorRGB))
    dryhippo.ht()
    wn.update()
def load_frame(frame):
    
    init_frame = frame.convert("RGB")
    new_frame = init_frame.resize(grid_size, resample=Image.Resampling.BILINEAR)

    matrix = np.array(new_frame)
    return matrix





def check_if_gif(link):
    try:
        #load webpage, spoof firefox so it looks like a real browser
        response = requests.get(link, headers={"User-Agent": "Mozilla/5.0"})
        with Image.open(BytesIO(response.content)) as img:
            if img.format == 'GIF':
                return "gif"
            else:
                return "img"
    except UnidentifiedImageError:
        return "error"






def play_gif(gif, current_frame=0):
    gif.seek(current_frame)
    matrix = load_frame(gif)

    next_index = (current_frame + 1) % gif.n_frames

    delay = gif.info.get("duration", 100)

    
    wn.ontimer(lambda: play_gif(gif, next_index), delay)
    matrix_sequencing(matrix)
    if delay == 0:
        delay = 100






def load_image(link):
    print("wsg gang")
    #load webpage, spoof firefox so it looks like a real browser
    response = requests.get(link, headers={"User-Agent": "Mozilla/5.0"})
    
    #load initial image from requests (I LOVE PY REQUESTS ITS SO BEAUTIFUL <3 )
    init_image = Image.open(BytesIO(response.content)).convert("RGB")
    
    
    #pixelize image as user requests, ---- the BILINEAR option is just a method of calculating pixel color
    image = init_image.resize(grid_size, resample=Image.Resampling.BILINEAR)
    
    matrix = np.array(image)
    return matrix

def get_me_grid_size():
    #ask use for grid size in a tuple
    grid_size = (int(input("grid x: ")), int(input("grid y: ")))
    return grid_size

def pixel(c):
	"""
	ngl just straight copied this from the turtle pixel art one
	"""
	dryhippo.pendown()
	dryhippo.color(c)
	dryhippo.begin_fill()
	dryhippo.seth(0)
	dryhippo.forward((200/grid_size[0]))
	dryhippo.seth(270)
	dryhippo.forward(200/grid_size[1])
	dryhippo.seth(180)
	dryhippo.forward(200/grid_size[0])
	dryhippo.seth(90)
	
	dryhippo.end_fill()
	dryhippo.penup()
	
	

#
#
#
#START SEQUENCE
#
#
#

print("be warned, this program doesn\'t work with all links because it\'s a bot")


#LOAD URL
url = input("image link: ")
#CHECK IF GIF
selection = check_if_gif(url)
grid_size = get_me_grid_size()



#do their sequencing depending on which they are
if selection == "img":
    matrix = load_image(url)
    matrix_sequencing(matrix)
    
elif selection == "gif":
    response = requests.get(url, headers={"User-Agent": "Mozilla/5.0"})
    gif = Image.open(BytesIO(response.content))
    play_gif(gif, 0)
        
else:
    print("didnt work, try again")


dryhippo.ht()

wn.mainloop()

#
#
#
#END SEQUENCE
#
#
#














