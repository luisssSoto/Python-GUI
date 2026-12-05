from tkinter import  Tk, Frame, Button, Text, Canvas

# CONSTANTS
BLUE = "#306998"
LIGHT_BLUE = "#4B8BBE"
YELLOW = "#FFD43B"
LIGHT_YELLOW = "#FFE873"
GRAY = "#646464"
FONT_NAME = "Courier"


class TypeDisappearText:
    def __init__(self):
        self.window = Tk()
        self.window.title("Disappearing Text Writting App")
        self.window.config(padx=40, pady=40, bg=BLUE)
        self.timer = None
        self.compare_job = None

    # ------------ UI CONTROLS -------------
        # Buttons
        self.controls = Frame(self.window)
        self.controls.pack(pady=20)
        self.controls.config(bg=LIGHT_YELLOW)
        self.start_btn = Button(self.controls, text='Start', command=self.start, bg=YELLOW,).grid(row=0, column=0, padx=5, pady=5)
        self.restart_btn = Button(self.controls, text="Restart", command=self.restart, bg=BLUE).grid(row=0, column=2, padx=5, pady=5)

        # Written Words
        self.written_words_controls = Frame(self.window)
        self.written_words_controls.pack(pady=20)
        self.written_words_controls.config(bg=LIGHT_YELLOW) 
        self.text = Text(self.written_words_controls, width=25)
        self.text.config(font=(FONT_NAME, 15))
        self.text.grid(row=0, column=1, padx=40, pady=40)
        self.text.insert("0.0", "Click Start to Start..." + '\n')
        self.text.bind('<Button-1>', self.click )

        # Timer Canvas
        self.time_canvas = Canvas(self.written_words_controls, width=600, height=50, bg=LIGHT_YELLOW, highlightthickness=0)
        self.time_canvas.grid(row=2, column=1)
        self.timer_text = self.time_canvas.create_text(150, 10, text="05:00", font=(FONT_NAME, 18, "bold"), fill="black")


    # ------------ FUNCTIONS -------------
    def _cancel_jobs(self):
        if self.timer is not None:
            self.window.after_cancel(self.timer)
            self.timer = None
        if self.compare_job is not None:
            self.window.after_cancel(self.compare_job)
            self.compare_job = None

    def click(self, event):
            self.text.delete(0, 100)

    def count_down(self):
        current_text = self.text.get("1.0", "end-1c")
        if current_text != self.last_text:
            # User started typing again while counting down
            self.last_text = current_text
            self.seconds_left = 5
            self.time_canvas.itemconfig(self.timer_text, text=f"{self.seconds_left:02d}")
            self.timer = None
            return
        if self.seconds_left > 0:
            self.time_canvas.itemconfig(self.timer_text, text=f"{self.seconds_left:02d}")
            self.seconds_left -= 1
            self.timer = self.window.after(1000, self.count_down)
        else:
            self.timer = None
            self.text.config(state="disabled")
            self.time_canvas.itemconfig(self.timer_text, text="The time is over!")
         
    
    def compare_text(self):
        current_text = self.text.get("1.0", "end-1c")
        if current_text != self.last_text:
            self.last_text = current_text
            self.seconds_left = 5
            self.time_canvas.itemconfig(self.timer_text, text=f"{self.seconds_left:02d}")
            if self.timer is not None:
                self.window.after_cancel(self.timer)
                self.timer = None
        elif self.timer is None:
            self.count_down()
        self.compare_job = self.window.after(1000, self.compare_text)


    def start(self):
        self._cancel_jobs()
        self.text.config(state='normal')
        self.text.delete("0.0", "end")
        self.text.focus()
        self.last_text = ""
        self.seconds_left = 5
        self.time_canvas.itemconfig(self.timer_text, text=f"{self.seconds_left:02d}")
        self.compare_job = self.window.after(1000, self.compare_text)

    def restart(self):
        self.window.after_cancel(self.timer)
        self.time_canvas.itemconfig(self.timer_text, text="00:05")