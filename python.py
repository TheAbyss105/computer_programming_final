from io import BytesIO
import requests
import numpy as np
import time
from PIL import Image, UnidentifiedImageError
import turtle


#FUNCTION DEFINITIONS


##DOCUMENTATION -- SO BUILDING EACH FRAME TAKES HELLA TIME SO LOADING GIFS IS HARD
##THIS FUNCTION DOES THAT BUT LIKE BEFORE DRAWING THEM ITS SO BEAUTIFUL
def preload_frames(gif):
    frames = []

    #so im ngl it took me a second to figure out how to do this and im writing it down for future use
    #python is so simple its ridiculous
    #getattr() is basically just getting an object's attribute
    #that was so terrible
    #basically this line would just be checking to see if n_frames exists as an attribute, so gif.n_frames
    #if it does, it'll return the result
    #if it doesnt, itll return 1
    #some images just dont load as gifs or are corrupted asf, so i need to default to 1
    #TOOK ME SO LONG TO FIGURE OUT RAHHHH >:(
    frame_count = getattr(gif, "n_frames", 1)

    for frame in range(frame_count):
        gif.seek(frame)

        frame_but_rgb = gif.convert("RGB").copy()
        done_frame = frame_but_rgb.resize(grid_size, resample=Image.Resampling.BILINEAR)

        #create the array of fricking frame arrays
        #genuienly crashout worthy structuring but i have no clue how to do this in a smarter fashion
        frames.append(np.array(done_frame))
    return frames






### ALSO STRAIGHT OFF OF STACK OVERFLOW -------




closed_by_enter = False
active_timer_id = None


def _canvas_alive():
    try:
        return bool(wn is not None and wn.getcanvas().winfo_exists())
    except Exception:
        return False


def reset_turtle_globals():
    turtle.TurtleScreen._RUNNING = True
    turtle._screen = None
    turtle._turtles = []
    turtle.Turtle._screen = None
    turtle.Turtle._pen = None


def close_on_enter(event=None):
    global closed_by_enter, active_timer_id
    if closed_by_enter:
        return "break"
    closed_by_enter = True
    try:
        canvas = wn.getcanvas()
        if active_timer_id is not None:
            try:
                canvas.after_cancel(active_timer_id)
            except Exception:
                pass
            active_timer_id = None
        try:
            canvas.unbind("<Escape>")
        except Exception:
            pass
        try:
            top = canvas.winfo_toplevel()
            top.unbind("<Escape>")
            top.quit()
        except Exception:
            try:
                wn.bye()
            except Exception:
                pass
    except Exception:
        pass
    try:
        turtle.TurtleScreen._RUNNING = False
    except Exception:
        pass
    return "break"


def finish_window():
    try:
        wn.bye()
    except Exception:
        try:
            canvas = wn.getcanvas()
            top = canvas.winfo_toplevel()
            top.destroy()
        except Exception:
            pass
    try:
        turtle.TurtleScreen._RUNNING = False
        turtle._screen = None
        turtle._turtles = []
        turtle.Turtle._screen = None
        turtle.Turtle._pen = None
    except Exception:
        pass

### END -------------------------------------






def matrix_sequencing(matrix):
    if closed_by_enter or not _canvas_alive():
        return
    dryhippo.clear()


    for y, row in enumerate(matrix):
        for x, colorRGB in enumerate(row):
            pixel(tuple(colorRGB),
                  ((x + 1) * (200 / grid_size[0])) - 200, #init_x
                  200 - (y * (200 / grid_size[1])), #init_y
                  200/grid_size[0], #forward_x
                  200/grid_size[1]#forward_y


                  )
    dryhippo.ht()
    if closed_by_enter or not _canvas_alive():
        return
    wn.update()




### I COPY AND PASTED THIS ONE STRAIGHT OFF OF STACK OVERFLOW, ITS NOT MINE


def rgb_to_hex(rgb):
    return f"#{int(rgb[0]):02x}{int(rgb[1]):02x}{int(rgb[2]):02x}"


def make_pixel_grid(grid_x, grid_y):
    #so instead of using turtle we go straight to the tkinter access level, which is a layer beneath turtle
    canvas = wn.getcanvas()
    dx = 200.0 / grid_x
    dy = 200.0 / grid_y
    cell_ids = []

    for y in range(grid_y):
        row_ids = []
        top_y = 200.0 - (y * dy)
        bottom_y = top_y - dy
        for x in range(grid_x):
            left_x = -200.0 + (x * dx)
            right_x = left_x + dx
            # RAHHH MORE MATHS
            rect_id = canvas.create_rectangle(
                left_x, -top_y, right_x, -bottom_y,
                outline="", fill="#000000"
            )
            row_ids.append(rect_id)
        cell_ids.append(row_ids)

    return cell_ids


def fast_matrix_sequencing(matrix, cell_ids):
    if closed_by_enter or not _canvas_alive():
        return
    canvas = wn.getcanvas()

    for y, row in enumerate(matrix): #enumerate returns index, value
        row_ids = cell_ids[y]
        for x, rgb in enumerate(row):
            canvas.itemconfig(row_ids[x], fill=rgb_to_hex(rgb))
    if closed_by_enter or not _canvas_alive():
        return
    wn.update()

def fast_play_gif(frames, cell_ids, delay, index=0):
    global active_timer_id
    if closed_by_enter or not _canvas_alive():
        return
    fast_matrix_sequencing(frames[index], cell_ids)
    next_index = ((index + 1) % len(frames))

    if not closed_by_enter and _canvas_alive():
        active_timer_id = wn.getcanvas().after(int(delay), lambda: fast_play_gif(frames, cell_ids, delay, next_index))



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








def play_gif(frames, delay, index=0):
    global active_timer_id
    if closed_by_enter or not _canvas_alive():
        return

    #smh it requires you to have something inside the array thing, index just grabs all
    matrix_sequencing(frames[index])

    next_index = ((index+1) % (len(frames)))



    if not closed_by_enter and _canvas_alive():
        active_timer_id = wn.getcanvas().after(int(delay), lambda: play_gif(frames, delay, next_index))




def load_image(link):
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
    print("turtle limits: 100x100 for an image or 30x30 for a gif")
    print("tkinter limits: 1000x1000 for an image or 100x100 for a gif    (fastest gif is 75x75)")
    uselessTemporaryValue = int(input("grid x: "))
    grid_size = (uselessTemporaryValue, uselessTemporaryValue)
    return grid_size


#hoo boy i had to revamp this entire function using actual math so turtle would frickin run faster
def pixel(c, init_x, init_y, forward_x, forward_y):
    """
    originally this was copied straight from the thing but then it was way too slow
    beacuse i was running turtle.seth every line
    so i had to use maths now T-T
    """

    dryhippo.goto(init_x, init_y)
    dryhippo.pendown()
    dryhippo.color(c)
    dryhippo.begin_fill()
    dryhippo.goto(init_x + forward_x, init_y)
    dryhippo.goto(init_x + forward_x, init_y - forward_y)
    dryhippo.goto(init_x, init_y - forward_y)
    dryhippo.goto(init_x, init_y)

    dryhippo.end_fill()
    dryhippo.penup()




#
#
#
#START SEQUENCE
#
#
#
print("WELCOME TO \n------------\nPROJECT FRAMETHROWER\n------------\n")
time.sleep(1.5)
print("GIVE US AN IMAGE OR GIF, WE MAKE IT IN PYTURTLE \n")
time.sleep(2.5)
print("istg if anyone thinks this is ai\njust ask me and i WILL explain every\nsingle part to you and how it works \n\n")

time.sleep(3)

while True:
    turtleSelection = input("this program can either use turtle or the underneath tkinter layer to render the image/gifs. I have to include the turtle version so i can get graded. turtle/tkinter: ").lower()
    print("")
    print(f"you selected: {turtleSelection}\n\n")
    time.sleep(0.7)
    print("be warned, this program doesn\'t work with all links because it\'s a bot\n")
    time.sleep(0.7)
    print("TEST GIF LINK: https://tinyurl.com/fixedisraelgif")
    print("TEST IMAGE LINK: https://tinyurl.com/pikachutestimage")

    #LOAD URL
    url = input("image link: ")
    print("\n")

    #CHECK IF GIF
    selection = check_if_gif(url)
    grid_size = get_me_grid_size()
    print("\nHIT ESC TO EXIT WINDOW\n")
    time.sleep(1)


    closed_by_enter = False

    if turtleSelection == "turtle":
        reset_turtle_globals()

        #pyturtle defs, NOTE -- only do after grabbing inputs because it creates a window
        dryhippo = turtle.Turtle()
        wn = turtle.Screen()
        wn.tracer(0)
        dryhippo.speed(0)
        wn.colormode(255)
        dryhippo.ht()

        time.sleep(1)
        wn.listen()
        wn.onkey(close_on_enter, "Escape")
        canvas = wn.getcanvas()
        canvas.bind("<Escape>", close_on_enter)
        canvas.winfo_toplevel().bind("<Escape>", close_on_enter)
        canvas.winfo_toplevel().protocol("WM_DELETE_WINDOW", close_on_enter)

        #do their sequencing depending on which they are
        if selection == "img":
            matrix = load_image(url)
            matrix_sequencing(matrix)
            dryhippo.ht()
            wn.mainloop()
            finish_window()

        elif selection == "gif":
            response = requests.get(url, headers={"User-Agent": "Mozilla/5.0"})
            with Image.open(BytesIO(response.content)) as gif:
                delay = gif.info.get("duration", 100)
                frames = preload_frames(gif)
            #INITIAL SEQUENCE LAUNCHER, CONTINUES ITSELF IN THE FUNCTION
            if grid_size[0] > 50:
                delay = 0
            play_gif(frames, delay, 0)
            dryhippo.ht()
            wn.mainloop()
            finish_window()

        else:
            print("didnt work, try again")

    elif turtleSelection == "tkinter":
        reset_turtle_globals()
        #pyturtle defs, NOTE -- only do after grabbing inputs because it creates a window
        dryhippo = turtle.Turtle()
        wn = turtle.Screen()
        wn.tracer(0)
        dryhippo.speed(0)
        wn.colormode(255)
        dryhippo.ht()

        time.sleep(1)
        wn.listen()
        wn.onkey(close_on_enter, "Escape")
        canvas = wn.getcanvas()
        canvas.bind("<Escape>", close_on_enter)
        canvas.winfo_toplevel().bind("<Escape>", close_on_enter)
        canvas.winfo_toplevel().protocol("WM_DELETE_WINDOW", close_on_enter)

        if selection == "img":
            matrix = load_image(url)
            fast_matrix_sequencing(matrix, make_pixel_grid(grid_size[0], grid_size[1]))
            wn.mainloop()
            finish_window()

        elif selection == "gif":
            response = requests.get(url, headers={"User-Agent": "Mozilla/5.0"}, timeout=10)
            with Image.open(BytesIO(response.content)) as gif:
                delay = gif.info.get("duration", 100)
                frames = preload_frames(gif)
            if grid_size[0] > 100 or grid_size[1] > 100:
                delay = 0
            fast_play_gif(frames, make_pixel_grid(grid_size[0], grid_size[1]), delay, 0)
            wn.mainloop()
            finish_window()

        else:
            print("didnt work, try again")

    else:
        print("prolly a typo, please try again")
        continue

    again = input("\nagain? y/n: ").lower().strip()
    
    if again != 'y' and again != 'yes':
        print("PROJECT FLAMETHROWER OUT")
        break


#
#
#
#END SEQUENCE
#
#
#