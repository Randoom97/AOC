from input import input

def textToFunc(button):
    def makeAppend(appendValue):
        def append(value):
            return value * 10 + appendValue
        return append
    def makeMul(mulValue):
        def mul(value):
            return value * mulValue
        return mul
    def makeDiv(divValue):
        def div(value):
            return value // divValue
        return div
    def makeReplace(fromValue, toValue):
        def replace(value):
            chars = list(str(value))
            for i in range(len(chars)):
                if chars[i] == fromValue:
                    chars[i] = toValue
            return int(''.join(chars))
        return replace
    def octal(value):
        return int(f"{value:o}")
    def backspace(value):
        return value // 10
    
    if button == 'bksp':
        return backspace
    if button == 'oct':
        return octal
    if button[0] == '*':
        return makeMul(int(button[1:]))
    if button[0] == '/':
        return makeDiv(int(button[1:]))
    if button.find('->') > 0:
        arrowIndex = button.find('->')
        return makeReplace(button[:arrowIndex], button[arrowIndex+2:])
    return makeAppend(int(button))

buttons = list(map(textToFunc, input))

# part 1
# possible = set()
# for i in range(len(buttons)):
#     v1 = buttons[i](0)
#     for j in range(len(buttons)):
#         v2 = buttons[j](v1)
#         for k in range(len(buttons)):
#             possible.add(buttons[k](v2))
# print(sum(possible))

# part 2
possible = set([0])
current = set([0])
while True:
    new = set()
    for value in current:
        for button in buttons:
            newValue = button(value)
            if newValue >= 10000 or newValue in possible:
                continue
            new.add(newValue)
    if len(new) == 0:
        break
    possible.update(new)
    current = new
print(sum(possible))



