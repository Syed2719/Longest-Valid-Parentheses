def longestValidParentheses(s):
    stack = [-1]
    max_length = 0

    for i in range(len(s)):
        if s[i] == '(':
            stack.append(i)
        else:
            stack.pop()

            if not stack:
                stack.append(i)
            else:
                length = i - stack[-1]
                max_length = max(max_length, length)

    return max_length


s = input("Enter parentheses string: ")
result = longestValidParentheses(s)

print("Longest valid parentheses length:", result)
