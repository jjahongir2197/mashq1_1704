class Student:
    def __init__(self, name):
        self.name = name
        self.attendance = []

    def add_attendance(self, day, status):
        self.attendance.append((day, status))

    def total_present(self):
        count = 0
        for day, status in self.attendance:
            if status == "present":
                count += 1
        return count

    def total_absent(self):
        count = 0
        for day, status in self.attendance:
            if status == "absent":
                count += 1
        return count

    def show_attendance(self):
        print("Talaba:", self.name)
        for day, status in self.attendance:
            print(day, "-", status)

        print("Kelgan:", self.total_present())
        print("Kelmagan:", self.total_absent())


def main():
    s = Student("Ali")

    s.add_attendance("Dushanba", "present")
    s.add_attendance("Seshanba", "absent")
    s.add_attendance("Chorshanba", "present")

    s.show_attendance()


main()
