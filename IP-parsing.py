IP = input()
position = ''
point = 0


for i, char in enumerate(IP):
    if char != '.':
        position += char
    elif char == '.':
        point += 1
        
    if char == '.' or i+1 == len(IP):
        if position == '':
            print('Invalid IPv4')
            break
        elif not(position.isdigit()):
            print('Invalid IPv4')
            break
        elif position[0] == '0' and len(position) > 1:
            print('Invalid IPv4')
            break
        elif (i+1 == len(IP)) and (char == '.'):
            print('Invalid IPv4')
            break
        elif point > 3:
            print('Invalid IPv4')
            break
        elif int(position) > 255 or int(position) < 0:
            print('Invalid IPv4')
            break
        elif i+1 == len(IP):
            if point == 3:
                print('Valid IPv4')
            else:
                print('Invalid IPv4')
        
        position = ''
# parsing IP
