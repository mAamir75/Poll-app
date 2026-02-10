amount = int(input("Enter the amount: "))
notes = [5000, 1000, 500, 100, 50, 20, 10, 5, 2, 1]
note_count = {}
for note in notes:
    if amount >= note:
        count = amount // note
        note_count[note] = count
        amount = amount % note  
for note, count in note_count.items():
    print(count,note)
