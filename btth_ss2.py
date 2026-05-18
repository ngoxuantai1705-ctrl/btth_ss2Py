from datetime import datetime

# --- 1. INPUT ---
name = input("Nhap ten benh nhan: ").strip()
year_birth = int(input("Nhap nam sinh: "))
days = int(input("Nhap so ngay bi benh: "))
temp = float(input("Nhap nhiet do co the (C): "))
cost = float(input("Nhap chi phi kham: "))

current_year = datetime.now().year

# --- 2. VALIDATION (KIEM TRA HOP LE) ---
if name == "":
    print("Ten khong hop le")
    exit()

if year_birth < 1900 or year_birth > current_year:
    print("Nam sinh khong hop le")
    exit()

if days < 0:
    print("So ngay benh khong hop le")
    exit()

if temp < 30 or temp > 45:
    print("Nhiet do khong hop le")
    exit()

if cost <= 0:
    print("Chi phi khong hop le")
    exit()

# --- 3. CALCULATIONS (TINH TOAN) ---
age = current_year - year_birth
surcharge = cost * 0.1
total_cost = cost + surcharge

# --- 4. HEALTH CLASSIFICATION (PHAN LOAI SUC KHOE) ---
if temp > 38 and days > 3:
    status = "Nguy hiem"
elif temp > 38:
    status = "Sot cao"
elif temp > 37.5:
    status = "Sot nhe"
else:
    status = "Binh thuong"

# --- 5. PRIORITY NESTED IF (MUC UU TIEN LONG NHAU) ---
if status == "Nguy hiem":
    if age > 60:
        priority = "Cap cuu"
    else:
        priority = "Uu tien cao"
else:
    priority = "Binh thuong"

# --- 6. COST LEVEL TERNARY (PHAN LOAI CHI PHI RUT GON) ---
cost_level = "Cao" if total_cost > 500000 else "Thap"

# --- 7. OUTPUT (GIAO DIEN PHIEU XUAT) ---
print("\nKET QUA")
print("Ten:", name)
print("Tuoi:", age)
print("Nhiet do:", temp, "C")
print("So ngay benh:", days)

print("\nTinh trang:", status)
print("Muc do uu tien:", priority)

print("\nTong chi phi:", total_cost, "VND")
print("Muc chi phi:", cost_level)