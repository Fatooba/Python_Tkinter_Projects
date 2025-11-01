import tkinter as tk
from tkinter import Label, messagebox
import random


class SearchVisualizer:
       def __init__(self, root):
              self.root = root
              self.root.title("Search Algorith Visualizer")
              self.root.geometry("1400x400")
              self.root.resizable(False, False)
              

              my_Title = Label(root, text="Binary Search Algorithm", font=("Helvetica", 25, "bold"), fg="#333")
              my_Title.pack()
              
              self.array = sorted(random.sample(range(1, 100), 10))

              self.create_widgets()


       def create_widgets(self):
              top_frame = tk.Frame(self.root)
              top_frame.pack(pady=50)

              tk.Label(top_frame, text="Enter number to search:", font=("Helvetica", 15, "bold"), fg="#333").pack(side=tk.LEFT)
              self.entry = tk.Entry(top_frame, width=50)
              self.entry.pack(side=tk.LEFT, ipady=6, padx=5)
              tk.Button(top_frame, text="Search", font=("Helvetica", 13, "bold"), fg="#333",  command=self.start_search).pack(side=tk.LEFT)
              
              # Main visualization frames
              self.linear_frame = tk.LabelFrame(self.root, text="Linear Search", font=("Helvetica", 12, "bold"), fg="#333")
              self.linear_frame.pack(side=tk.LEFT, padx=40, pady=40)
              self.linear_inner = tk.Frame(self.linear_frame)
              self.linear_inner.pack(padx=10, pady=10) 

              self.binary_frame = tk.LabelFrame(self.root, text="Binary Search", font=("Helvetica", 12, "bold"), fg="#333")
              self.binary_frame.pack(side=tk.RIGHT, padx=40, pady=40)
              self.binary_inner = tk.Frame(self.binary_frame)
              self.binary_inner.pack(padx=10, pady=10)


              # Display array visually
              self.linear_labels = []
              self.binary_labels = []
              

              for val in self.array:
                  lbl = tk.Label(self.linear_frame, text=str(val), width=5, height=2, borderwidth=3, relief="groove")
                  lbl.pack(side=tk.LEFT, padx=5, pady=5)
                  self.linear_labels.append(lbl)

                  lbl2 = tk.Label(self.binary_frame, text=str(val), width=5, height=2, borderwidth=3, relief="groove")
                  lbl2.pack(side=tk.LEFT, padx=5, pady=5)
                  self.binary_labels.append(lbl2)

              self.linear_arrow = tk.Label(self.linear_frame, text="")
              self.linear_arrow.pack()
              self.binary_arrow = tk.Label(self.binary_frame, text="")
              self.binary_arrow.pack()

       def start_search(self):
        try:
            target = int(self.entry.get())
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid number")
            return

        self.reset_labels()
        self.linear_arrow.config(text="")
        self.binary_arrow.config(text="")

        self.linear_index = 0
        self.binary_low = 0
        self.binary_high = len(self.array) - 1

        self.linear_search_step(target)
        self.binary_search_step(target) 
       
       def reset_labels(self):
           for lbl in self.linear_labels + self.binary_labels:
               lbl.config(bg="SystemButtonFace")

       def linear_search_step(self, target):
        if self.linear_index >= len(self.array):
            return
        for i, lbl in enumerate(self.linear_labels):
            if i == self.linear_index:
                lbl.config(bg="yellow")
                self.linear_arrow.place(x=lbl.winfo_x()+10, y=lbl.winfo_y()+50)
            else:
                lbl.config(bg="SystemButtonFace")

        if self.array[self.linear_index] == target:
            self.linear_labels[self.linear_index].config(bg="lightgreen")
            return
        self.linear_index += 1
        self.root.after(500, lambda: self.linear_search_step(target))


       def binary_search_step(self, target):
        if self.binary_low > self.binary_high:
            return

        mid = (self.binary_low + self.binary_high) // 2

        for i, lbl in enumerate(self.binary_labels):
            if self.binary_low <= i <= self.binary_high:
                lbl.config(bg="lightblue")
            else:
                lbl.config(bg="SystemButtonFace")

        self.binary_arrow.place(x=self.binary_labels[mid].winfo_x()+10, y=self.binary_labels[mid].winfo_y()+50)

        if self.array[mid] == target:
            self.binary_labels[mid].config(bg="lightgreen")
            return
        elif self.array[mid] < target:
            self.binary_low = mid + 1
        else:
            self.binary_high = mid - 1

        self.root.after(500, lambda: self.binary_search_step(target))


if __name__ == "__main__":
    root = tk.Tk()
    app = SearchVisualizer(root)
    root.mainloop()

