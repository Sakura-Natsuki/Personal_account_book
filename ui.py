import tkinter as tk
from tkinter import ttk,messagebox
from models import Bill
from storage import add_bills,load_bills
from visual import plot_category_pie

class BillBookApp:

    def __init__(self,root):
        self.root = root 
        self.root.title("个人记账本")
        self.setup_ui()

    def setup_ui(self):
        tabControl = ttk.Notebook(self.root)
        self.tab_add = ttk.Frame(tabControl)
        self.tab_view = ttk.Frame(tabControl)
        tabControl.add(self.tab_add,text = "添加账单")
        tabControl.add(self.tab_view,text = "查看账单")
        tabControl.pack(expand = 1,fill = "both")
        self.setup_add_tab()
        self.setup_view_tab()

    def setup_add_tab(self):
        ttk.Label(self.tab_add,text = "日期(YY--MM--DD)").grid(column = 0,row = 0)
        self.date_entry = ttk.Entry(self.tab_add)
        self.date_entry.grid(column = 1,row = 0)

        ttk.Label(self.tab_add,text = "类别").grid(column = 0,row = 1)
        self.category_entry = ttk.Entry(self.tab_add)
        self.category_entry.grid(column = 1,row = 1)

        ttk.Label(self.tab_add,text = "金额").grid(column = 0,row = 2)
        self.amount_entry = ttk.Entry(self.tab_add)
        self.amount_entry.grid(column = 1,row = 2)

        ttk.Label(self.tab_add,text = "描述").grid(column = 0,row = 3)
        self.description_entry = ttk.Entry(self.tab_add)
        self.description_entry.grid(column = 1,row = 3)

        ttk.Button(self.tab_add,text = "保存",command = self.save_bill).grid(column = 1,row = 4)
        ttk.Button(self.tab_add,text = "可视化",command = plot_category_pie).grid(column = 1,row = 5)

    def setup_view_tab(self):
        self.tree = ttk.Treeview(self.tab_view,columns = ('日期','类别','金额','描述'),show = 'headings')

        for col in ('日期','类别','金额','描述'):
            self.tree.heading(col, text = col)

        self.tree.pack(fill = tk.BOTH,expand = 1)

        self.refresh_view()

    def save_bill(self):
        date = self.date_entry.get()

        category = self.category_entry.get()

        try:
            amount = float(self.amount_entry.get())
        except ValueError:
            messagebox.showerror("输入错误：输入的必须为数字")
            return
        
        description = self.description_entry.get()

        bill = Bill(date,category,amount,description)

        add_bills(bill)
        messagebox.showinfo("提示","保存成功")

        self.clear_entries()
        self.refresh_view()

    def clear_entries(self):
        self.date_entry.delete(0,tk.END)
        self.category_entry.delete(0,tk.END)     
        self.amount_entry.delete(0,tk.END)
        self.description_entry.delete(tk.END)

    def refresh_view(self):
        for item in self.tree.get_children():
            self.tree.delete(item)

        for bill in load_bills():
            self.tree.insert('',tk.END,values = (bill.date,bill.category,bill.amount,bill.description))

def run_app():
    root = tk.Tk()
    app = BillBookApp(root)
    root.mainloop()