import tkinter as tk
from tkinter import ttk, messagebox

def hitung_total(*args):
    try:
        harga = int(entry_harga.get())
        jumlah = int(entry_jumlah.get())
        total = harga * jumlah
        entry_ttl_harga.delete(0, tk.END)
        entry_ttl_harga.insert(0, str(total))
    except:
        entry_ttl_harga.delete(0, tk.END)

def simpan_data():
    kode = entry_kode.get()
    nama = entry_nama.get()
    pembeli = entry_pembeli.get()
    tgl_beli = entry_tgl_beli.get()
    harga = entry_harga.get()
    jumlah = entry_jumlah.get()
    ttl_harga = entry_ttl_harga.get()
    keterangan = combo_keterangan.get()

    if (kode == "" or nama == "" or pembeli == "" or
        tgl_beli == "" or harga == "" or jumlah == "" or
        ttl_harga == "" or keterangan == ""):
        messagebox.showwarning("Peringatan", "Semua data harus diisi!")
        return

    tree.insert("", "end", values=(
        kode, nama, pembeli, tgl_beli,
        harga, jumlah, ttl_harga, keterangan
    ))

    for entry in (entry_kode, entry_nama, entry_pembeli,
                  entry_tgl_beli, entry_harga,
                  entry_jumlah, entry_ttl_harga):
        entry.delete(0, tk.END)

    combo_keterangan.set("")

# ================= WINDOW =================
root = tk.Tk()
root.title("Input Data Barang")
root.geometry("700x550")
root.configure(bg="#66CDAA")  # background utama

# ================= STYLE TTK ================
style = ttk.Style()
style.theme_use("default")

style.configure(
    "Treeview.Heading",
    background="#FFB6C1",
    foreground="white",
    font=("Arial", 10, "bold")
)

style.configure(
    "Treeview",
    background="#FFDEAD",
    foreground="black",
    rowheight=25,
    fieldbackground="#FFDEAD"
)

style.map("Treeview", background=[("selected", "#FA8072")])

frame_input = tk.Frame(root)
frame_input.pack(pady=10)

# ================= INPUT =================
tk.Label(frame_input, text="Kode Barang").grid(row=0, column=0, sticky="w")
entry_kode = tk.Entry(frame_input)
entry_kode.grid(row=0, column=1)

tk.Label(frame_input, text="Nama Barang").grid(row=1, column=0, sticky="w")
entry_nama = tk.Entry(frame_input)
entry_nama.grid(row=1, column=1)

tk.Label(frame_input, text="Nama Pembeli").grid(row=2, column=0, sticky="w")
entry_pembeli = tk.Entry(frame_input)
entry_pembeli.grid(row=2, column=1)

tk.Label(frame_input, text="Tanggal Pembelian").grid(row=3, column=0, sticky="w")
entry_tgl_beli = tk.Entry(frame_input)
entry_tgl_beli.grid(row=3, column=1)
tk.Label(frame_input, text="(YYYY-MM-DD)").grid(row=3, column=2)

tk.Label(frame_input, text="Harga").grid(row=4, column=0, sticky="w")
entry_harga = tk.Entry(frame_input)
entry_harga.grid(row=4, column=1)
entry_harga.bind("<KeyRelease>", hitung_total)

tk.Label(frame_input, text="Jumlah").grid(row=5, column=0, sticky="w")
entry_jumlah = tk.Entry(frame_input)
entry_jumlah.grid(row=5, column=1)
entry_jumlah.bind("<KeyRelease>", hitung_total)

tk.Label(frame_input, text="Total Harga").grid(row=6, column=0, sticky="w")
entry_ttl_harga = tk.Entry(frame_input, state="normal")
entry_ttl_harga.grid(row=6, column=1)

tk.Label(frame_input, text="Keterangan").grid(row=7, column=0, sticky="w")
combo_keterangan = ttk.Combobox(
    frame_input,
    values=["Lunas", "Belum Lunas", "Piutang"],
    state="readonly"
)
combo_keterangan.grid(row=7, column=1)

tk.Button(frame_input, text="Simpan", command=simpan_data)\
    .grid(row=8, column=0, columnspan=3, pady=10)

# ================= TABEL =================
frame_tabel = tk.Frame(root)
frame_tabel.pack()

columns = (
    "kode", "nama", "pembeli",
    "tgl_beli", "harga",
    "jumlah", "ttl_harga", "keterangan"
)

tree = ttk.Treeview(frame_tabel, columns=columns, show="headings")

for col in columns:
    tree.heading(col, text=col.capitalize())
    tree.column(col, width=100)

tree.pack(fill="x")

root.mainloop()
