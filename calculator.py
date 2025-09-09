#calculator
import math
x = math.pi
print('==================')
print('Area Calculator ◀️')
print('==================')

print('1. Triangle')
print('2. Rectangle')
print('3. Square')
print('4. Circle')
print('5. Quit')

shape = int(input('Which shape(1,5):'))
if shape == 1:
            base = float(input('Base:'))
            height = float(input('Height:'))
            area = (base * height)/2
            print(f'The area is {area}')
elif shape == 2:
    length = float(input('Length:'))
    width = float(input('Width:'))
    area = (length*width)
    print(f'The area is {area}')
elif shape == 3:
    side = float(input('Side:'))
    area = side ** 2
    print(f'The area is {area}')
elif shape == 4:
    radius = float(input('Radius:'))
    area = x*((radius)**2)
    print(f'The area is {area}')
else :
    print('Invalid')
    
                     

      
                         
