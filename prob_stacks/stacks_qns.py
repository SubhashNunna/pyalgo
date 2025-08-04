from basic_stack import Stack

def is_match(p1, p2):
    if p1 == "(" and p2 == ")":
        return True
    elif p1 == "{" and p2 == "}":
        return True
    elif p1 == "[" and p2 == "]":
        return True
    else:
        return False
    
def is_paranthesis_balanced(string):
    is_balanced = True
    s = Stack()
    index = 0

    while index < len(string) and is_balanced:
        paren = string[index]
        if paren in "({[":
            s.push(paren)
        else:
            if s.is_empty():
                is_balanced = False
                break
            else:
                top = s.pop()
                if not is_match(top, paren):
                    is_balanced = False
                    break
        index += 1

        if s.is_empty() and is_balanced:
            return True
        else:
            return False

def is_palindrome(string):
    stack = Stack()
    for i in range(len(string)):
        stack.push(string[i])
    rev_string = ""
    while not stack.is_empty():
        rev_string += stack.pop()
    return rev_string

def convert_dec_int_to_binary(integer):
    if integer == 0:
        return 0    
    s = Stack()
    while integer > 0:
        remainder = integer % 2
        s.push(remainder)
        integer = integer // 2
    bin_num = ""
    while not s.is_empty():
        bin_num += str(s.pop())
    return bin_num

# print(convert_dec_int_to_binary(56))