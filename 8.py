class Deque:
    def __init__(self):
        self.data = []

    def add_front(self, item):
        self.data.insert(0, item)

    def add_rear(self, item):
        self.data.append(item)

    def remove_front(self):
        if self.data:
            return self.data.pop(0)
        return None

    def remove_rear(self):
        if self.data:
            return self.data.pop()
        return None

    def is_empty(self):
        return len(self.data) == 0


def is_palindrome(phrase):
    dq = Deque()

    cleaned = ""
    for c in phrase.lower():
        if c.isalnum():
            cleaned += c

    for c in cleaned:
        dq.add_rear(c)

    while len(dq.data) > 1:
        if dq.remove_front() != dq.remove_rear():
            return False

    return True


text = input("Enter phrase: ")

result = is_palindrome(text)

print("Result:", result)
