import brain
from capture import capture_frame

print("Kare cekiliyor...")
img = capture_frame()

q1 = "Kamerada ne goruyorsun?"
a1, t1 = brain.ask(q1, img)
print(f"\nSoru 1: {q1}\nRobin: {a1}\n[{t1:.2f} sn]")

q2 = "Sana az once ne sordum?"
a2, t2 = brain.ask(q2)
print(f"\nSoru 2: {q2}\nRobin: {a2}\n[{t2:.2f} sn]")
