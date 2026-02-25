from tkinter import *
from tkinter import messagebox
import sqlite3

conn = sqlite3.connect("food ordering system final.db")
cursor = conn.cursor()
cursor.execute("DROP TABLE IF EXISTS users")
cursor.execute("CREATE TABLE IF NOT EXISTS users (username TEXT, password TEXT)")
conn.commit()

root = Tk()
root.title("Food Ordering System")
root.geometry("1000x650")
root.configure(bg="#FFF8E7")  
cart_items = {}  
menu_prices = {
    "Momo": 120,
    "Pizza": 350,
    "Burger": 180,
    "Drinks": 60
}
def image(path, size=150):
    img = PhotoImage(file=path)
    return img.subsample(max(img.width()//size,1), max(img.height()//size,1))

logoimg = image("images/logo.png")
momoimg = image("images/momo.png")
pizzaimg = image("images/pizza.png")
burgerimg = image("images/burger.png")
drinkimg = image("images/drink.png")

def showpassword():
    if show_pass.get() == 1:
        entry_password.config(show="")
    else:
        entry_password.config(show="*")
def login():
    username = entry_username.get()
    password = entry_password.get()
    cursor.execute("SELECT * FROM users WHERE username=? AND password=?", (username, password))
    if cursor.fetchone():
        login_frame.pack_forget()
        menubox.pack(fill="both", expand=True)
    else:
        messagebox.showerror("Oops!", "Wrong login details")
def signupwindow():
    signupwin = Toplevel()
    signupwin.title("Create Account")
    signupwin.geometry("320x380")
    signupwin.configure(bg="#FFF8E7")
    Label(signupwin, text="Create Your Account", font=("Arial", 16, "bold"), bg="#FFF8E7", fg="#4B0082").pack(pady=10)
    Label(signupwin, text="Username", bg="#FFF8E7", fg="#4B0082").pack()
    new_username = Entry(signupwin)
    new_username.pack(pady=5)
    Label(signupwin, text="Password", bg="#FFF8E7", fg="#4B0082").pack()
    new_password = Entry(signupwin, show="*")
    new_password.pack(pady=5)
    def register_account():
        if new_username.get() and new_password.get():
            cursor.execute("INSERT INTO users VALUES (?,?)", (new_username.get(), new_password.get()))
            conn.commit()
            messagebox.showinfo("Success!", "Account created successfully!")
            signupwin.destroy()
        else:
            messagebox.showwarning("Error", "Please fill all fields")
    Button(signupwin, text="Register", bg="#4B0082", fg="white", width=20, command=register_account).pack(pady=20)
def addtocart(item_name):
    if item_name in cart_items:
        cart_items[item_name] += 1
    else:
        cart_items[item_name] = 1
    cart_refresh()
def remove_from_cart():
    selected = cart_listbox.curselection()
    if not selected:
        return
    item_text = cart_listbox.get(selected[0])
    item_name = item_text.split(" x")[0]
    if cart_items[item_name] > 1:
        cart_items[item_name] -= 1
    else:
        del cart_items[item_name]
    cart_refresh()
def cart_refresh():
    cart_listbox.delete(0, END)
    total_amount = 0
    for item, qty in cart_items.items():
        price = menu_prices[item] * qty
        cart_listbox.insert(END, f"{item} x{qty} - Rs.{price}")
        total_amount += price
    total_label.config(text=f"Total: Rs. {total_amount}")
def place_order():
    if not cart_items:
        messagebox.showwarning("Empty Cart", "Add some items first!")
        return
    total_amount = sum(menu_prices[item]*qty for item, qty in cart_items.items())
    order_summary = "\n".join(f"{item} x{qty} - Rs.{menu_prices[item]*qty}" for item, qty in cart_items.items())
    messagebox.showinfo("Order Placed", f"Your order:\n{order_summary}\n\nTotal: Rs. {total_amount}")
    cart_items.clear()
    cart_refresh()
login_frame = Frame(root, bg="#FFEFD5")
login_frame.pack(fill="both", expand=True)

Label(login_frame, image=logoimg, bg="#FFEFD5").pack(pady=10)
Label(login_frame, text="Food Ordering System Login", font=("Arial", 20, "bold"), bg="#FFEFD5", fg="#4B0082").pack(pady=10)

Label(login_frame, text="Username", bg="#FFEFD5", fg="#4B0082").pack()
entry_username = Entry(login_frame, width=30, font=("Arial",12))
entry_username.pack(pady=5)

Label(login_frame, text="Password", bg="#FFEFD5", fg="#4B0082").pack()
entry_password = Entry(login_frame, show="*", width=30, font=("Arial",12))
entry_password.pack(pady=5)

show_pass = IntVar()
Checkbutton(login_frame, text="Show Password", variable=show_pass, command=showpassword, bg="#FFEFD5", fg="#4B0082").pack()

Button(login_frame, text="Login", bg="#4B0082", fg="white", width=25, font=("Arial",12), command=login).pack(pady=10)
Button(login_frame, text="Create New Account", bg="#FF4500", fg="white", width=25, font=("Arial",12), command=signupwindow).pack()

menubox = Frame(root, bg="#FFF8E7")

Label(menubox, text="🍽 FOOD MENU", font=("Arial", 22, "bold"), bg="#FFF8E7", fg="#FF4500").pack(pady=10)

imagesbox = Frame(menubox, bg="#FFF8E7")
imagesbox.pack(pady=10)

Button(imagesbox, image=momoimg, text="Momo", compound="top", width=150, height=150,
       bg="#FFE4E1", fg="#4B0082", font=("Arial",12,"bold"), command=lambda: addtocart("Momo")).grid(row=0,column=0,padx=15)
Button(imagesbox, image=pizzaimg, text="Pizza", compound="top", width=150, height=150,
       bg="#FFE4E1", fg="#4B0082", font=("Arial",12,"bold"), command=lambda: addtocart("Pizza")).grid(row=0,column=1,padx=15)
Button(imagesbox, image=burgerimg, text="Burger", compound="top", width=150, height=150,
       bg="#FFE4E1", fg="#4B0082", font=("Arial",12,"bold"), command=lambda: addtocart("Burger")).grid(row=0,column=2,padx=15)
Button(imagesbox, image=drinkimg, text="Drinks", compound="top", width=150, height=150,
       bg="#FFE4E1", fg="#4B0082", font=("Arial",12,"bold"), command=lambda: addtocart("Drinks")).grid(row=0,column=3,padx=15)

cartbox = Frame(menubox, bg="#FFF0F5", bd=2, relief="ridge")
cartbox.pack(pady=20, padx=20)

Label(cartbox, text="🛒 Your Cart", font=("Arial",16,"bold"), bg="#FFF0F5", fg="#FF4500").pack(pady=5)
cart_listbox = Listbox(cartbox, width=45, height=10, font=("Arial",12))
cart_listbox.pack()

Button(cartbox, text="➖ Remove Item", bg="#FF6347", fg="white", width=20, font=("Arial",12), command=remove_from_cart).pack(pady=5)
total_label = Label(cartbox, text="Total: Rs. 0", font=("Arial",14,"bold"), fg="#228B22", bg="#FFF0F5")
total_label.pack(pady=10)
Button(cartbox, text="✅ Place Order", bg="#32CD32", fg="white", width=20, font=("Arial",12), command=place_order).pack(pady=5)

root.mainloop()