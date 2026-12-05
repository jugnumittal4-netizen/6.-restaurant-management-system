from tkinter import tk
from tkinter import ttk,messagebox
class restaurant():
    def __init__(self, root):
        self.root =  root
        root.title("restaurant management system")
        self.menu_items = {
            "fries meal":2,
            "burger": 3, 
            "pizza":5,
            "chips":2,
            "drinks":1,
            "lunch":2
        }
        self.exchange = 97
        self.setup_background(root)
        Frame = ttk.Frame(root)
        Frame.place(relx=0.5 , rely = 0.5,anchor = "center")
        ttk.Label(Frame,text = "text management system",
        font = ("arial",20,"bold")).grid(row = 0, columnspan = 3,padx = 10,pady = 10)
        self.menu_labels = {}
        self.menu_quantites = {}
        for i , (item,price) in enumerate(self.menu_items.items, start = 1):
            label = ttk.Label(Frame,text =f"" {item}($(price))):",
                                                     font = ("arial",12))
            label.grid (row = i, column = 0,padx = 10,pady = 5)
            self.menu_labels[item] = label
            quantity_entry = ttk.Entry(frame,width = 5)
            quantity_entry.grid (row = i,column = 1 , padx = 10,pady= 5)
            self.menu_quantities[item] = quantity_entry
        self.currency_var = tk.StringVar()
        ttk.Label(
            frame,
            text = "currency",
            front = ("Arial ", 12)

        ).grid(
            row = len(self.men_items)+1
            column = 0,
            padx = 10,
            pady = 5
        )
        currency_dropdown = ttk.Combobox(
            frame,
            textvariable = self.currency_var,
            state= "readonly",
            width= 18,
            values=("USD","INR")

        )
        currency_dropdown.grid(
            row = len(self.menu_items)+1
            column = 1,
            padx  =10,
            pady = 5
        )
        currency_var.trace("w",self.update_menu_prices)
        order_butten = tk.Button(
            frame,
            text = "Place Order",
            command = self.place_order
        )
        order_button.grid(
            row = len(self.menu_items)+2
            columnspan = 3
            padx = 10
            pady = 10

        )
    def setup_background(self,root):
        bg_width,bg_hieght = 800,600
        canvas = tk.Cavas(root, width = bg_width, hieght = bg_hieght)
        canvas.pack()
        orignal_package = tk.PhotoImage(file = "res.png")
        backgrond_image = original_image.subsample(
            original_image.width()//bg_width,
            original_image.hieght()//bg_hieght


        )
        canvas.create_image(0,0,anchor = tk.NW, image = background_image)
        canvas.image = background_image
    def update_menu_prices(self, *args):
        currency  = self.currency_var.get()
        symbol = "₹" if currency =  "INR" else  "$"
        rate = self.exchange if currency == "INR" else 1
        for item, label in self.menu_labels.items():
            price =self.menu_items[item]*rate
            label.config(text = f"{item}({symbol}{price})")
    def place_order(self):
        total_cost = 0
        order_summery = "order summery"
        currency = self.currency_var.get()
       

    