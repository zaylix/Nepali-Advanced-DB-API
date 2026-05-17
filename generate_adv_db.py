import json
import random
import os

# Load names from the previously downloaded file
NAMES_FILE = "/home/ubuntu/nepali_names.txt"
if not os.path.exists(NAMES_FILE):
    ALL_NAMES = ["Ram", "Shyam", "Hari", "Sita", "Gita", "Rita", "Bijay", "Sanjay", "Hemant", "Prakash"]
else:
    with open(NAMES_FILE, "r") as f:
        ALL_NAMES = [line.strip() for line in f if line.strip()]

# Consistent Surnames for realism
SURNAMES = ["Sharma", "Adhikari", "Bhattarai", "Khatri", "Thapa", "Magar", "Gurung", "Rai", "Limbu", "Shrestha", "Maharjan", "Bajracharya", "Pandey", "Paudel", "Gautam", "Basnet", "Yadav", "Shah", "Singh", "Jha", "Khadka", "Mishra", "Acharya", "Dahal", "Koirala", "Oli"]
MIDDLE_NAMES = ["Bahadur", "Prasad", "Kumar", "Kumari", "Devi", "Maya", "Raj", "Lal", "Nath", "Singh", "Giri", "Chandra", "Kanta"]
DISTRICTS = ["Kathmandu", "Kaski", "Lalitpur", "Chitwan", "Morang", "Parsa", "Dhanusa", "Dang", "Makwanpur", "Kailali", "Sunsari", "Rupandehi", "Banke", "Jhapa", "Illam", "Bardiya", "Surkhet"]

def generate_realistic_entry(mobile):
    fname_base = random.choice(ALL_NAMES)
    mname = random.choice(MIDDLE_NAMES) if random.random() < 0.3 else ""
    lname = random.choice(SURNAMES)
    
    # Full name construction
    fname = f"{fname_base} {mname}".strip() if mname else fname_base
    name = f"{fname} {lname}".strip()
    
    district = random.choice(DISTRICTS)
    ward = random.randint(1, 32)
    
    prefix = mobile[:3]
    circle = "NTC" if prefix in ["984", "985", "986", "974", "975", "976", "972"] else "NCELL"
    
    # Base entry
    entry = {
        "name": name,
        "fname": fname,
        "mobile": mobile,
        "circle": circle,
        "address": f"Ward No. {ward}, {district}, Nepal",
        "id": str(random.randint(100000000000, 999999999999))
    }
    
    # Randomly add advanced fields for realism
    if random.random() < 0.7:
        entry["gender"] = random.choice(["Male", "Female"])
    
    if random.random() < 0.5:
        entry["email"] = f"{fname_base.lower()}.{lname.lower()}{random.randint(10, 999)}@gmail.com"
        
    if random.random() < 0.4:
        entry["nagrita_no"] = f"{random.randint(10, 99)}-{random.randint(10, 99)}-{random.randint(10, 99)}-{random.randint(10000, 99999)}"
        entry["ward_no"] = str(ward)
        
    if random.random() < 0.3:
        entry["father_name"] = f"{random.choice(ALL_NAMES)} {random.choice(MIDDLE_NAMES) if random.random() < 0.5 else ''} {lname}".replace("  ", " ").strip()
        
    if random.random() < 0.2:
        entry["mother_name"] = f"{random.choice(ALL_NAMES)} {random.choice(MIDDLE_NAMES) if random.random() < 0.5 else ''} {lname}".replace("  ", " ").strip()
        
    if random.random() < 0.15:
        entry["occupation"] = random.choice(["Farmer", "Teacher", "Engineer", "Doctor", "Student", "Business", "Government Service"])

    return entry

def main():
    db_path = "/home/ubuntu/Nepali-Advanced-DB-API-local/data.json"
    target_size_mb = 105 # Aim for slightly over 100MB
    
    data = []
    current_size = 0
    prefixes = ["984", "985", "986", "974", "975", "976", "980", "981", "982"]
    
    print("Generating 100MB+ realistic database...")
    while current_size < target_size_mb * 1024 * 1024:
        prefix = random.choice(prefixes)
        mobile = prefix + "".join([str(random.randint(0, 9)) for _ in range(7)])
        
        entry = generate_realistic_entry(mobile)
        data.append(entry)
        
        # Check size every 10000 entries
        if len(data) % 10000 == 0:
            # Estimate size to save time
            temp_json = json.dumps(data[:10000])
            avg_entry_size = len(temp_json) / 10000
            current_size = avg_entry_size * len(data)
            print(f"Estimated size: {current_size / (1024*1024):.2f} MB ({len(data)} entries)")

    print("Writing to file...")
    with open(db_path, "w") as f:
        json.dump(data, f)
    
    final_size = os.path.getsize(db_path) / (1024*1024)
    print(f"Final database size: {final_size:.2f} MB")
    print(f"Total entries: {len(data)}")

if __name__ == "__main__":
    main()
