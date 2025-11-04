#first mission#
def binary(num):
    return bin(num)[2:]

def method2(num2, s):
    b = str(num2)
    if len(b) < s:
        b = "0" * (s - len(b)) + b

    chart = [int(i) for i in b]
    for i in range(len(chart)):
        if chart[i] == 0:
            chart[i] = 1
        else:
            chart[i] = 0

    inverted = ''.join(str(i) for i in chart)

    return inverted


number = int(input("enter a number: "))
sib = int(input("how many bits: "))

inverted = method2(binary(number), sib)   
add_1 = int(inverted, 2) + 1             
result = format(add_1, f'0{sib}b')        

print("Binary:", binary(number))
print("Two's complement:", result)
