import tkinter as tk
from tkinter import scrolledtext, messagebox

# ------------------ Disk Scheduling Algorithms ------------------

def fcfs(requests, initial_head):
    total_seek = 0
    current_head = initial_head
    sequence = [current_head]
    for req in requests:
        move = abs(current_head - req)
        total_seek += move
        current_head = req
        sequence.append(current_head)
    return total_seek, sequence


def sstf(requests, initial_head):
    total_seek = 0
    current_head = initial_head
    sequence = [current_head]
    remaining = requests.copy()
    while remaining:
        nearest = min(remaining, key=lambda x: abs(x - current_head))
        move = abs(current_head - nearest)
        total_seek += move
        current_head = nearest
        sequence.append(current_head)
        remaining.remove(nearest)
    return total_seek, sequence


def scan(requests, initial_head, max_cylinder=199):
    total_seek = 0
    current_head = initial_head
    sequence = [current_head]
    remaining = sorted(requests)
    left = [r for r in remaining if r < current_head]
    right = [r for r in remaining if r >= current_head]
    for r in right + [max_cylinder] + left[::-1]:
        move = abs(current_head - r)
        total_seek += move
        current_head = r
        sequence.append(current_head)
    return total_seek, sequence


def c_scan(requests, initial_head, max_cylinder=199):
    total_seek = 0
    current_head = initial_head
    sequence = [current_head]
    remaining = sorted(requests)
    left = [r for r in remaining if r < current_head]
    right = [r for r in remaining if r >= current_head]
    for r in right + [max_cylinder, 0] + left:
        move = abs(current_head - r)
        total_seek += move
        current_head = r
        sequence.append(current_head)
    return total_seek, sequence


def look(requests, initial_head):
    total_seek = 0
    current_head = initial_head
    sequence = [current_head]
    remaining = sorted(requests)
    left = [r for r in remaining if r < current_head]
    right = [r for r in remaining if r >= current_head]
    for r in right + left[::-1]:
        move = abs(current_head - r)
        total_seek += move
        current_head = r
        sequence.append(current_head)
    return total_seek, sequence


# ------------------ Tkinter GUI ------------------

class DiskSchedulerGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("I/O Device Scheduling Simulator")
        self.requests = []

        tk.Label(root, text="Enter Request:").pack()
        self.request_entry = tk.Entry(root)
        self.request_entry.pack()
        tk.Button(root, text="Add Request", command=self.add_request).pack()

        self.request_list = scrolledtext.ScrolledText(root, height=5)
        self.request_list.pack()

        tk.Label(root, text="Initial Head Position:").pack()
        self.head_entry = tk.Entry(root)
        self.head_entry.pack()
        self.head_entry.insert(0, "50")

        self.algo_var = tk.StringVar(value="FCFS")
        algos = ["FCFS", "SSTF", "SCAN", "C-SCAN", "LOOK"]
        for algo in algos:
            tk.Radiobutton(root, text=algo, variable=self.algo_var, value=algo).pack(anchor=tk.W)

        tk.Button(root, text="Run Simulation", command=self.run_simulation).pack()
        self.output = scrolledtext.ScrolledText(root, height=10)
        self.output.pack()

    def add_request(self):
        try:
            req = int(self.request_entry.get())
            if 0 <= req <= 199:
                self.requests.append(req)
                self.request_list.insert(tk.END, f"{req}\n")
                self.request_entry.delete(0, tk.END)
            else:
                messagebox.showerror("Error", "Request must be between 0 and 199.")
        except ValueError:
            messagebox.showerror("Error", "Invalid input. Enter a number.")

    def run_simulation(self):
        if not self.requests:
            messagebox.showerror("Error", "No requests available.")
            return
        try:
            initial_head = int(self.head_entry.get())
            if not (0 <= initial_head <= 199):
                messagebox.showerror("Error", "Head position must be between 0 and 199.")
                return

            algo = self.algo_var.get()
            if algo == "FCFS":
                total_seek, sequence = fcfs(self.requests, initial_head)
            elif algo == "SSTF":
                total_seek, sequence = sstf(self.requests, initial_head)
            elif algo == "SCAN":
                total_seek, sequence = scan(self.requests, initial_head)
            elif algo == "C-SCAN":
                total_seek, sequence = c_scan(self.requests, initial_head)
            elif algo == "LOOK":
                total_seek, sequence = look(self.requests, initial_head)

            throughput = len(self.requests) / total_seek if total_seek > 0 else 0
            self.output.delete(1.0, tk.END)
            self.output.insert(tk.END, f"Algorithm: {algo}\n")
            self.output.insert(tk.END, f"Sequence: {sequence}\n")
            self.output.insert(tk.END, f"Total Seek Time: {total_seek}\n")
            self.output.insert(tk.END, f"Throughput: {throughput:.2f}\n")

        except ValueError:
            messagebox.showerror("Error", "Invalid head position.")


if __name__ == "__main__":
    root = tk.Tk()
    app = DiskSchedulerGUI(root)
    root.mainloop()
