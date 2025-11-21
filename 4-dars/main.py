
while True:
    kitoblar = input("kitoblar kiriting: ")
    
    kitob = []
    kitob.append(kitoblar)

    stop = input("Stopmi: ")

    if stop == "Stop":
        print(f"Siz kiritgan kitoblar {kitob}: ")
        break