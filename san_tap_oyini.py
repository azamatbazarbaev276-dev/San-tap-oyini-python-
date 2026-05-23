
import random
a = random.randrange(1,10)
while True:
    b = int(input("san jaz: "))
    if b == a:
        print('✅duris taptin')
        break
    elif b < a:
        print("⬆️ joqari")
    elif b > a:
        print("⬇️ paslew")