from abc import ABC, abstractmethod


class Employee(ABC):
    """
    Lớp nhân viên trừu tượng
    """

    def __init__(self, employee_id, name):
        self.employee_id = employee_id
        self.name = name

    def display_info(self):
        """
        Hiển thị thông tin nhân viên
        """
        print(f"Mã NV: {self.employee_id} | Họ tên: {self.name}")

    @abstractmethod
    def calculate_salary(self):
        """
        Tính lương
        """
        pass


class FullTimeEmployee(Employee):
    """
    Nhân viên toàn thời gian
    """

    def __init__(self,employee_id,name,base_salary,bonus):
        super().__init__(employee_id, name)
        self.base_salary = base_salary
        self.bonus = bonus

    def calculate_salary(self):
        return self.base_salary + self.bonus

    def display_info(self):
        print(f"Mã NV: {self.employee_id} | Họ tên: {self.name} | Loại: Full-time")


class PartTimeEmployee(Employee):
    """
    Nhân viên bán thời gian
    """

    def __init__(self,employee_id,name,working_hours,hourly_rate):
        super().__init__(employee_id, name)
        self.working_hours = working_hours
        self.hourly_rate = hourly_rate

    def calculate_salary(self):
        return self.working_hours * self.hourly_rate

    def display_info(self):
        print(
            f"Mã NV: {self.employee_id} | "
            f"Họ tên: {self.name} | "
            f"Loại: Part-time"
        )


class InternEmployee(Employee):
    """
    Thực tập sinh
    """

    def __init__(self,employee_id,name,allowance):
        super().__init__(employee_id, name)
        self.allowance = allowance

    def calculate_salary(self):
        return self.allowance

    def display_info(self):
        print(f"Mã NV: {self.employee_id} | Họ tên: {self.name} | Loại: Intern")


employees = [
    FullTimeEmployee("E001","Nguyen Van A",15000000,3000000),
    PartTimeEmployee("E002","Tran Thi B",80,50000),
    InternEmployee("E003","Le Van C",3000000)
]


def display_employees(employee_list):
    """
    Hiển thị danh sách nhân viên
    """
    print("\n--- DANH SÁCH NHÂN VIÊN ---")

    for employee in employee_list:
        employee.display_info()


def display_salaries(employee_list):
    """
    Hiển thị bảng lương
    """
    print("\n--- BẢNG LƯƠNG NHÂN VIÊN ---")

    for employee in employee_list:
        salary = employee.calculate_salary()

        print(f"{employee.employee_id} | {employee.name} | Lương: {salary:,.0f} VND")


def main():
    while True:
        print("\n=== EMPLOYEE SALARY MANAGER ===")
        print("1. Xem danh sách nhân viên")
        print("2. Tính lương toàn bộ nhân viên")
        print("3. Thoát chương trình")
        print("================================")
        choice = input("Chọn chức năng (1-3): ")

        match choice:

            case "1":
                display_employees(employees)

            case "2":
                display_salaries(employees)

            case "3":
                print("\nCảm ơn bạn đã sử dụng Employee Salary Manager!")
                break

            case _:
                print("\nLựa chọn không hợp lệ. Vui lòng thử lại.")


if __name__ == "__main__":
    main()