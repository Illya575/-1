class PhoneBook:
    def __init__(self, size=10):
        self.size = size
        self.table = [[] for _ in range(size)]
        self.count = 0

    def _hash(self, key):
        return sum(ord(c) for c in key) % self.size

    def add(self, name, phone):
        index = self._hash(name)

        for item in self.table[index]:
            if item[0] == name:
                item[1] = phone
                return

        self.table[index].append([name, phone])
        self.count += 1

    def get(self, name):
        index = self._hash(name)

        for item in self.table[index]:
            if item[0] == name:
                return item[1]

        return "Not found"

    def remove(self, name):
        index = self._hash(name)

        for item in self.table[index]:
            if item[0] == name:
                self.table[index].remove(item)
                self.count -= 1
                return "Deleted"

        return "Not found"


phonebook = PhoneBook()

phonebook.add("Ivan", "+380501112233")
phonebook.add("Anna", "+380671234567")
phonebook.add("Oleh", "+380931234999")

print("Get Ivan:", phonebook.get("Ivan"))
print("Get Anna:", phonebook.get("Anna"))
print("Get Unknown:", phonebook.get("Petro"))

print("Remove Anna:", phonebook.remove("Anna"))
print("Get Anna after delete:", phonebook.get("Anna"))
