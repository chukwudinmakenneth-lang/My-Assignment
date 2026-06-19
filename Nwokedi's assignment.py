
DIVIDER='------------------------------'
def exercise_1():

    full_name = "Nwokedi Chukwudinma"
    first_name = "Nwokedi"
    shift = len(first_name)          # 7
 
    def encrypt(text, n):
        result = ""
        for ch in text:
            if ch.isalpha():
                base = ord('A') if ch.isupper() else ord('a')
                result += chr((ord(ch) - base + n) % 26 + base)
            else:
                result += ch
 
 
        return result
 
    def decrypt(text, n):
        return encrypt(text, -n)
 
    encrypted = encrypt(full_name, shift)
    decrypted = decrypt(encrypted, shift)
 
    print(f"Original  : {full_name}")
    print(f"Shift     : {shift} (length of '{first_name}')")
    print(f"Encrypted : {encrypted}")
    print(f"Decrypted : {decrypted}")
    print()
 
    print(DIVIDER)
    print("EXERCISE 7 — Budget vs Reality")
    print(DIVIDER)
 
    expenses = [
        ("Data Subscription",   2000,  2000),
        ("Lunch (Mon–Fri)",     5000,  6200),
        ("Transport",           3000,  3800),
        ("Textbooks",           4000,  4000),
        ("Snacks",              1500,  2100),
        ("Laundry",             1000,   800),
        ("Phone Credit",        1000,  1500),
        ("Toiletries",          2500,  2200),
        ("Cinema",              2000,  2500),
        ("Printing/Stationery", 1000,  1350),
    ]
 
    total_over = sum(max(a - b, 0) for _, b, a in expenses)
    total_under = sum(max(b - a, 0) for _, b, a in expenses)
    total_budgeted = sum(b for _, b, _ in expenses)
    total_actual = sum(a for _, _, a in expenses)
    efficiency = (total_budgeted / total_actual * 100) if total_actual else 0
 
    worst = max(
        ((item, b, a) for item, b, a in expenses if a > b),
        key=lambda x: (x[2] - x[1]) / x[1],
        default=None,
    )
 
    print(f"{'Item':<25} {'Budgeted':>10} {'Actual':>10} {'Diff':>10}")
    print("-" * 58)
    for item, b, a in expenses:
        diff = a - b
        sign = "+" if diff > 0 else ""
        print(f"{item:<25} ₦{b:>8,} ₦{a:>8,} {sign}₦{diff:>7,}")
    print("-" * 58)
    print(f"{'TOTAL':<25} ₦{total_budgeted:>8,} ₦{total_actual:>8,}")
    print(f"\nTotal Overspend    : ₦{total_over:,}")
    print(f"Total Underspend   : ₦{total_under:,}")
    if worst:
        pct = (worst[2] - worst[1]) / worst[1] * 100
        print(f"Worst Over-budget  : {worst[0]} (+{pct:.1f}%)")
    print(f"Budget Efficiency  : {efficiency:.1f}%")
    print()
 

def exercise_8():
    
    print("EXERCISE 8 — The Vowel DNA Test")
 
    my_name = "Nwokedi Chukwudinma"
    mothers_name = "Dorcas Ahunna Nwokedi"
    street = "Mbutu ngwa"
 
    combined = (my_name + mothers_name + street).lower()
    no_spaces = combined.replace(" ", "")
 
    unique_letters = {c for c in no_spaces if c.isalpha()}
    vowels_set = set("aeiou")
    vowel_chars = [c for c in no_spaces if c in vowels_set]
    vowel_pct = len(vowel_chars) / len(no_spaces) * 100
 
    freq = {}
    for c in no_spaces:
        if c.isalpha():
            freq[c] = freq.get(c, 0) + 1
    most_repeated = max(freq, key=freq.get)
    has_all_vowels = vowels_set.issubset(unique_letters)
 
    print(f"Full String (raw) : '{my_name} / {mothers_name} / {street}'")
    print(f"Total Chars (no spaces): {len(no_spaces)}")
    print(f"Unique Letters    : {', '.join(sorted(unique_letters))}")
    print(f"Vowel Percentage  : {vowel_pct:.1f}%")
    print(f"Most Repeated     : '{most_repeated}' ({freq[most_repeated]} times)")
    print(f"Contains All 5 Vowels: {'Yes ✓' if has_all_vowels else 'No ✗'}")
    print()

def exercise_7():
    
    print("EXERCISE 7 — Budget vs Reality")
    
 
    expenses = [
        ("Data Subscription",   2000,  10000),
        ("Lunch (Mon–Fri)",     5000,  6200),
        ("Transport",           10000,  7500),
        ("Textbooks",           40000,  200000),
        ("Snacks",              1500,  2100),
        ("Laundry",             1000,   3000),
        ("Phone Credit",        1000,  2000),
        ("Toiletries",          2500,  2200),
        ("Charging",            2000,  2500),
        ("Printing/Stationery", 1000,  1350),
    ]
 
    total_over = sum(max(a - b, 0) for _, b, a in expenses)
    total_under = sum(max(b - a, 0) for _, b, a in expenses)
    total_budgeted = sum(b for _, b, _ in expenses)
    total_actual = sum(a for _, _, a in expenses)
    efficiency = (total_budgeted / total_actual * 100) if total_actual else 0
 
    worst = max(
        ((item, b, a) for item, b, a in expenses if a > b),
        key=lambda x: (x[2] - x[1]) / x[1],
        default=None,
    )
 
    print(f"{'Item':<25} {'Budgeted':>10} {'Actual':>10} {'Diff':>10}")
    print("-" * 58)
    for item, b, a in expenses:
        diff = a - b
        sign = "+" if diff > 0 else ""
        print(f"{item:<25} ₦{b:>8,} ₦{a:>8,} {sign}₦{diff:>7,}")
    print("-" * 58)
    print(f"{'TOTAL':<25} ₦{total_budgeted:>8,} ₦{total_actual:>8,}")
    print(f"\nTotal Overspend    : ₦{total_over:,}")
    print(f"Total Underspend   : ₦{total_under:,}")
    if worst:
        pct = (worst[2] - worst[1]) / worst[1] * 100
        print(f"Worst Over-budget  : {worst[0]} (+{pct:.1f}%)")
    print(f"Budget Efficiency  : {efficiency:.1f}%")
    print()
 
 
def exercise_4():
    print("EXERCISE 4 — Phone Contact Deduplicator")

 
    contacts = [
        "Chukwudi", "Amaka", "Tunde", "Blessing", "Emeka",
        "Ngozi", "Ayo", "Chisom", "Femi", "Kemi",
        # deliberate duplicates with variations
        "tunde ", " Amaka", "EMEKA", "chisom", "KEMI  ",
        "David", "Sandra", "Precious",
    ]
 
    cleaned = [c.strip().title() for c in contacts]
 
    seen = set()
    duplicates = []
    unique_contacts = []
    for c in cleaned:
        if c in seen:
            duplicates.append(c)
        else:
            seen.add(c)
            unique_contacts.append(c)
 
    print("Raw Contacts:")
    for i, c in enumerate(contacts, 1):
        print(f"  {i:>2}. '{c}'")
 
    print(f"\nCleaned & Unique ({len(unique_contacts)}):")
    for i, c in enumerate(sorted(unique_contacts), 1):
        print(f"  {i:>2}. {c}")
 
    print(f"\nDuplicates Removed ({len(duplicates)}): {', '.join(duplicates)}")
    print()
exercise_4()
exercise_7()